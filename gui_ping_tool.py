import os
import platform
import subprocess
import re
import threading
import tkinter as tk
from tkinter import ttk, messagebox, filedialog
from datetime import datetime

HISTORY_FILE = "ping_history.txt"


def ping_host(host):
    """Führt einen einzelnen Ping aus und gibt (Erfolg, Details, Latenz_oder_None) zurück."""
    is_windows = platform.system().lower() == "windows"
    param = "-n" if is_windows else "-c"
    command = ["ping", param, "1", "-w" if is_windows else "-W", "1000", host]

    try:
        startupinfo = None
        if is_windows:
            startupinfo = subprocess.STARTUPINFO()
            startupinfo.dwFlags |= subprocess.STARTF_USESHOWWINDOW

        output = subprocess.run(
            command,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            timeout=2,
            text=True,
            startupinfo=startupinfo,
        )

        if output.returncode == 0:
            match = re.search(
                r"(?:time|zeit)\s*[=<]?\s*(\d+(?:\.\d+)?)\s*ms",
                output.stdout,
                re.IGNORECASE,
            )
            if match:
                latency = float(match.group(1))
                return True, f"ONLINE ({latency:g} ms)", latency
            return True, "ONLINE", None
        return False, "OFFLINE: Keine Antwort", None
    except subprocess.TimeoutExpired:
        return False, "OFFLINE: Zeitüberschreitung", None
    except Exception as e:
        return False, f"Fehler: {e}", None


def save_to_history(host):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open(HISTORY_FILE, "a", encoding="utf-8") as f:
        f.write(f"{timestamp},{host}\n")


def clear_history_file():
    if os.path.exists(HISTORY_FILE):
        os.remove(HISTORY_FILE)


def load_history_stats():
    if not os.path.exists(HISTORY_FILE):
        return [], []

    try:
        with open(HISTORY_FILE, "r", encoding="utf-8") as f:
            lines = f.readlines()
    except Exception:
        return [], []

    recent_hosts = []
    host_counts = {}

    for line in reversed(lines):
        line = line.strip()
        if not line or "," not in line:
            continue
        _, host = line.split(",", 1)
        if host not in recent_hosts:
            recent_hosts.append(host)
        host_counts[host] = host_counts.get(host, 0) + 1

    frequent_hosts = [
        h for h, _ in sorted(host_counts.items(), key=lambda item: item[1], reverse=True)
    ]
    return recent_hosts[:10], frequent_hosts[:10]


class PingApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Advanced Network Ping Tool v2.1")
        self.root.geometry("620x680")
        self.root.minsize(540, 560)

        self.stop_event = threading.Event()
        self.ping_thread = None
        self.last_state = None
        self.log_entries = []
        self.reset_stats()

        self.style = ttk.Style()
        self.style.theme_use("clam")

        self.notebook = ttk.Notebook(root)
        self.notebook.pack(fill="both", expand=True, padx=10, pady=10)

        self.tab_main = ttk.Frame(self.notebook)
        self.tab_recent = ttk.Frame(self.notebook)
        self.tab_freq = ttk.Frame(self.notebook)

        self.notebook.add(self.tab_main, text="Ping-Test")
        self.notebook.add(self.tab_recent, text="Zuletzt verwendet")
        self.notebook.add(self.tab_freq, text="Häufig genutzt")

        self.setup_main_tab()
        self.setup_lists_tabs()

        self.notebook.bind("<<NotebookTabChanged>>", lambda e: self.refresh_lists())

    def reset_stats(self):
        self.sent_count = 0
        self.ok_count = 0
        self.latencies = []

    def setup_main_tab(self):
        preset_frame = ttk.LabelFrame(self.tab_main, text=" Schnellauswahl ")
        preset_frame.pack(fill="x", padx=12, pady=(10, 6))

        ttk.Button(preset_frame, text="Localhost", command=lambda: self.set_host("127.0.0.1")).pack(
            side="left", padx=5, pady=5, expand=True
        )
        ttk.Button(preset_frame, text="Router (GW)", command=lambda: self.set_host("192.168.1.1")).pack(
            side="left", padx=5, pady=5, expand=True
        )
        ttk.Button(preset_frame, text="Google DNS", command=lambda: self.set_host("8.8.8.8")).pack(
            side="left", padx=5, pady=5, expand=True
        )

        ttk.Label(
            self.tab_main, text="IP-Adresse oder Domain eingeben:", font=("Arial", 10, "bold")
        ).pack(pady=(8, 4))

        self.entry_host = ttk.Entry(self.tab_main, font=("Arial", 12), width=36)
        self.entry_host.pack(pady=4)
        self.entry_host.focus()
        self.entry_host.bind("<Return>", lambda event: self.toggle_ping())

        opt_frame = ttk.Frame(self.tab_main)
        opt_frame.pack(pady=6)

        self.var_loop = tk.BooleanVar(value=False)
        ttk.Checkbutton(
            opt_frame, text="Endlos-Ping (Loop)", variable=self.var_loop, command=self.on_loop_toggle
        ).pack(side="left", padx=8)

        self.var_sound = tk.BooleanVar(value=False)
        ttk.Checkbutton(
            opt_frame, text="Sound bei Statuswechsel", variable=self.var_sound
        ).pack(side="left", padx=8)

        ttk.Label(opt_frame, text="Intervall (s):").pack(side="left", padx=(8, 2))
        self.spin_interval = ttk.Spinbox(opt_frame, from_=0.5, to=60.0, increment=0.5, width=5)
        self.spin_interval.set("1.0")
        self.spin_interval.pack(side="left")

        btn_frame = ttk.Frame(self.tab_main)
        btn_frame.pack(pady=6)

        self.btn_ping = ttk.Button(btn_frame, text="Verbindung prüfen", command=self.toggle_ping)
        self.btn_ping.pack(side="left", padx=5)

        ttk.Button(btn_frame, text="Log speichern", command=self.export_log).pack(side="left", padx=5)
        ttk.Button(btn_frame, text="Log leeren", command=self.clear_log).pack(side="left", padx=5)

        self.lbl_result = tk.Label(
            self.tab_main,
            text="Status: Warte auf Eingabe...",
            font=("Arial", 11, "bold"),
            bg="#f5f5f5",
            fg="#616161",
            wraplength=520,
            relief="groove",
            bd=2,
            pady=8,
        )
        self.lbl_result.pack(fill="x", padx=12, pady=6)

        self.lbl_stats = ttk.Label(
            self.tab_main,
            text="Gesendet: 0 | Verlust: 0% | Min/Avg/Max: -",
            font=("Arial", 9),
        )
        self.lbl_stats.pack(pady=(0, 4))

        log_frame = ttk.LabelFrame(self.tab_main, text=" Protokoll ")
        log_frame.pack(fill="both", expand=True, padx=12, pady=(2, 10))

        self.txt_log = tk.Text(log_frame, height=8, font=("Consolas", 9), state="disabled", wrap="none")
        scroll_y = ttk.Scrollbar(log_frame, orient="vertical", command=self.txt_log.yview)
        self.txt_log.configure(yscrollcommand=scroll_y.set)
        self.txt_log.pack(side="left", fill="both", expand=True, padx=(6, 0), pady=6)
        scroll_y.pack(side="right", fill="y", padx=(0, 6), pady=6)

    def setup_lists_tabs(self):
        ttk.Label(
            self.tab_recent, text="Verlauf (Doppelklick zum Auswählen):", font=("Arial", 10)
        ).pack(pady=(10, 5))
        self.list_recent = tk.Listbox(self.tab_recent, font=("Arial", 11), height=12, selectbackground="#a6c8ff")
        self.list_recent.pack(fill="both", expand=True, padx=10, pady=5)
        self.list_recent.bind("<Double-Button-1>", lambda e: self.select_from_list(self.list_recent))

        ttk.Label(
            self.tab_freq, text="Häufig kontaktierte Hosts (Doppelklick zum Auswählen):", font=("Arial", 10)
        ).pack(pady=(10, 5))
        self.list_freq = tk.Listbox(self.tab_freq, font=("Arial", 11), height=12, selectbackground="#a6c8ff")
        self.list_freq.pack(fill="both", expand=True, padx=10, pady=5)
        self.list_freq.bind("<Double-Button-1>", lambda e: self.select_from_list(self.list_freq))

        ttk.Button(self.root, text="Verlauf löschen", command=self.clear_history).pack(pady=(0, 10))

    def get_interval(self):
        try:
            val = float(self.spin_interval.get().replace(",", "."))
            return max(0.2, min(300.0, val))
        except ValueError:
            return 1.0

    def set_host(self, host_ip):
        self.entry_host.config(state="normal")
        self.entry_host.delete(0, tk.END)
        self.entry_host.insert(0, host_ip)

    def on_loop_toggle(self):
        if not self.var_loop.get() and self.ping_thread and self.ping_thread.is_alive():
            self.stop_event.set()

    def toggle_ping(self):
        if self.ping_thread and self.ping_thread.is_alive():
            self.stop_event.set()
            self.btn_ping.config(state="disabled", text="Stoppe...")
            return

        host = self.entry_host.get().strip()
        if not host:
            messagebox.showwarning("Hinweis", "Das Eingabefeld darf nicht leer sein!")
            return

        if not re.match(r"^[a-zA-Z0-9.:-]+$", host):
            messagebox.showerror("Fehler", "Ungültiges Format für Hostname oder IP!")
            return

        save_to_history(host)
        self.last_state = None
        self.reset_stats()
        self.stop_event.clear()

        if self.var_loop.get():
            self.btn_ping.config(text="Stoppen")
            self.entry_host.config(state="disabled")
            self.ping_thread = threading.Thread(target=self._loop_ping_worker, args=(host,), daemon=True)
            self.ping_thread.start()
        else:
            self.btn_ping.config(state="disabled")
            self.lbl_result.config(text=f"Prüfung für {host} läuft...", fg="black", bg="#ffe0b2")
            threading.Thread(target=self._single_ping_worker, args=(host,), daemon=True).start()

    def _single_ping_worker(self, host):
        is_alive, msg, latency = ping_host(host)
        self.root.after(0, lambda: self._update_ui_result(host, is_alive, msg, latency, reset_btn=True))

    def _loop_ping_worker(self, host):
        while not self.stop_event.is_set():
            is_alive, msg, latency = ping_host(host)

            if self.stop_event.is_set():
                break

            if self.var_sound.get() and self.last_state is not None and self.last_state != is_alive:
                self.root.after(0, self.root.bell)

            self.last_state = is_alive
            self.root.after(
                0, lambda h=host, ia=is_alive, m=msg, lat=latency: self._update_ui_result(h, ia, m, lat, reset_btn=False)
            )
            self.stop_event.wait(self.get_interval())

        self.root.after(0, self._reset_ui_after_loop)

    def _update_ui_result(self, host, is_alive, msg, latency, reset_btn=False):
        timestamp = datetime.now().strftime("%H:%M:%S")
        display_text = f"[{timestamp}] {host}\n➔ {msg}"

        if is_alive:
            self.lbl_result.config(text=display_text, fg="white", bg="#2e7d32")
        else:
            self.lbl_result.config(text=display_text, fg="white", bg="#c62828")

        self.sent_count += 1
        if is_alive:
            self.ok_count += 1
            if latency is not None:
                self.latencies.append(latency)

        loss_pct = ((self.sent_count - self.ok_count) / self.sent_count) * 100
        if self.latencies:
            min_ms = min(self.latencies)
            avg_ms = sum(self.latencies) / len(self.latencies)
            max_ms = max(self.latencies)
            lat_text = f"{min_ms:g} / {avg_ms:.1f} / {max_ms:g} ms"
        else:
            lat_text = "-"

        self.lbl_stats.config(
            text=f"Gesendet: {self.sent_count} | Verlust: {loss_pct:.1f}% | Min/Avg/Max: {lat_text}"
        )

        log_line = f"[{timestamp}] {host} -> {msg}"
        self.log_entries.append(log_line)
        self.txt_log.config(state="normal")
        self.txt_log.insert(tk.END, log_line + "\n")
        self.txt_log.see(tk.END)
        self.txt_log.config(state="disabled")

        if reset_btn:
            self.btn_ping.config(state="normal")

    def _reset_ui_after_loop(self):
        self.btn_ping.config(text="Verbindung prüfen", state="normal")
        self.entry_host.config(state="normal")

    def clear_log(self):
        self.log_entries.clear()
        self.reset_stats()
        self.lbl_stats.config(text="Gesendet: 0 | Verlust: 0% | Min/Avg/Max: -")
        self.txt_log.config(state="normal")
        self.txt_log.delete("1.0", tk.END)
        self.txt_log.config(state="disabled")

    def export_log(self):
        if not self.log_entries:
            messagebox.showinfo("Info", "Es gibt noch keine Protokolleinträge zum Speichern.")
            return
        path = filedialog.asksaveasfilename(
            defaultextension=".txt",
            initialfile=f"ping_log_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt",
            filetypes=[("Textdatei", "*.txt"), ("CSV-Datei", "*.csv")],
        )
        if path:
            with open(path, "w", encoding="utf-8") as f:
                f.write("\n".join(self.log_entries) + "\n")
            messagebox.showinfo("Gespeichert", f"Protokoll wurde gespeichert unter:\n{path}")

    def select_from_list(self, listbox):
        selection = listbox.curselection()
        if selection:
            host = listbox.get(selection)
            self.set_host(host)
            self.notebook.select(self.tab_main)

    def clear_history(self):
        if messagebox.askyesno("Löschen", "Möchten Sie den gesamten Verlauf wirklich löschen?"):
            clear_history_file()
            self.refresh_lists()

    def refresh_lists(self):
        recent, freq = load_history_stats()
        self.list_recent.delete(0, tk.END)
        for host in recent:
            self.list_recent.insert(tk.END, host)

        self.list_freq.delete(0, tk.END)
        for host in freq:
            self.list_freq.insert(tk.END, host)


if __name__ == "__main__":
    window = tk.Tk()
    app = PingApp(window)
    window.mainloop()

