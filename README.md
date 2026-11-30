 
<p align="center">
  <ins><b><kbd>&nbsp;DESKTOP APPLICATION&nbsp;</kbd></b></ins>
</p>

<h1 align="center">
  ⚡ ADVANCED NETWORK PING TOOL (v2.1)
</h1>

<p align="center">
  <strong>Ein modernes, threadsicheres ICMP-Diagnosewerkzeug mit Live-Statistik, Protokoll-Export und Verlaufshistorie.</strong>
  <br />
  <i>Entwickelt mit Python, Tkinter und Multithreading für verzögerungsfreie Echtzeit-Netzwerkanalysen.</i>
</p>

<p align="center">
  <a href="#-deutsch">🇩🇪 Deutsch</a> • 
  <a href="#-english">🇺🇸 English</a> • 
  <a href="#-русский">🇷🇺 Русский</a> • 
  <a href="#-українська">🇺🇦 Українська</a>
</p>

---

## 🇩🇪 Deutsch

Die Anwendung bietet Netzwerkadministratoren und Entwicklern eine performante Oberfläche zur Echtzeit-Überwachung von Servern, Routern und Webseiten, inklusive Live-Statistik, Protokoll-Ansicht und sofortigem Abbruch im Loop-Modus.

### 🚀 Funktionen

- **Asynchrones Multithreading & sofortiges Stoppen 🧵**: Der Ping-Prozess läuft isoliert in einem Hintergrund-Thread (`threading.Thread`) und nutzt ein `threading.Event()` für verzögerungsfreies Beenden der Endlosschleife. Die Oberfläche bleibt auch bei Timeouts flüssig.
- **Endlos-Schleife, Intervall & Status-Tracker 🔄**: Kontinuierliche Netzwerk-Scans mit frei einstellbarem Intervall (`Spinbox`, z. B. `0.5` bis `60` Sekunden) und threadsicherer Audio-Benachrichtigung bei Statusänderungen (`Online ⇄ Offline`).
- **Live-Statistik & Protokoll-Export 📈**: Berechnet in Echtzeit gesendete Pings, Paketverlust in `%` sowie `Min / Avg / Max`-Latenz in `ms`. Alle Ergebnisse werden im scrollbaren Protokoll mitgeschnitten und lassen sich als `.txt` oder `.csv` exportieren.
- **Intelligentes Verlaufs-Caching 📊**: Speichert alle Abfragen persistent in `ping_history.txt`. Über ein tabbasiertes Notebook-Layout werden automatisch die Top 10 der zuletzt verwendeten sowie der am häufigsten kontaktierten Hosts angezeigt.
- **Cross-Plattform Parser 🌍**: Erkennt das Betriebssystem (Windows / Unix-Derivate) automatisch und extrahiert Latenzzeiten (`ms`) über reguläre Ausdrücke (`re`) inklusive Sub-Millisekunden-Angaben.
- **Presets & Quick-Select ⚡**: Schnellauswahl-Tasten für typische Diagnose-Ziele (`Localhost`, `Router (GW)`, `Google DNS`).

### 🛠️ Technologien

- **GUI-Framework**: Python Tkinter (`ttk`-Theming `clam`, `Notebook`, `Spinbox`, `Text`, `filedialog`)
- **Thread- & Prozess-Steuerung**: `threading` (`Event`) und `subprocess` mit unterdrücktem OS-Konsolenfenster (`STARTF_USESHOWWINDOW`) unter Windows
- **RegEx & Logging**: `re` zur Latenz-Extraktion sowie `datetime` für Zeitstempel und Protokoll-Export

### 📦 Installation & Ausführung

#### Ausführung aus dem Quellcode

Es wird eine Standard-Installation von Python 3.x benötigt. Das Tool nutzt ausschließlich Standardbibliotheken – es sind **keine** `pip install`-Abhängigkeiten erforderlich.

1. Repository klonen:

   ```bash
   git clone https://github.com/DEIN-BENUTZERNAME/network-ping-tool.git
   ```

2. In den Projektordner wechseln:

   ```bash
   cd network-ping-tool
   ```

3. Die Anwendung starten:

   ```bash
   python ping_tool.py
   ```

## 🇺🇸 English

A high-performance asynchronous ICMP diagnostic utility tailored for monitoring host availability, tracking live latency statistics, logging session history, and exporting diagnostic reports.

### 🚀 Features

- **Non-Blocking Multithreading & Instant Stop 🧵**: Runs ping checks in a background `threading.Thread` coordinated via `threading.Event()` so stopping a loop happens immediately without waiting for the next sleep cycle.
- **Continuous Loop, Custom Interval & Alerts 🔄**: Supports automated endless ping runs with an adjustable interval (`Spinbox`) and thread-safe notification chimes when a host switches between online and offline states.
- **Live Statistics & Log Export 📈**: Tracks sent packets, packet loss percentage, and `Min / Avg / Max` latency in `ms`, while streaming every check into a scrollable log with `.txt` and `.csv` export support.
- **History Notebook 📊**: Persists queried targets in `ping_history.txt` and displays the Top 10 most recent and most frequent hosts in dedicated tabs with double-click selection.
- **Cross-Platform Parser 🌍**: Adapts ping flags across Windows and Unix-like systems and parses response times (`ms`) via regular expressions (`re`).
- **Instant Target Presets ⚡**: Quick-select buttons for common endpoints (`Localhost`, `Router (GW)`, `Google DNS`).

### 🛠️ Technologies

- **Framework**: Python Tkinter (`ttk` `clam` theme, `Notebook`, `Spinbox`, `Text`, `filedialog`)
- **Concurrency & Process Control**: `threading` (`Event`) and `subprocess` with `STARTF_USESHOWWINDOW` on Windows
- **Parsing & Timestamps**: `re` for latency extraction and `datetime` for log entries and exports

### 📦 Installation & Setup

#### Running from Source

Requires a standard Python 3.x environment. Built purely on the Python standard library with zero third-party packages required.

1. Clone the repository:

   ```bash
   git clone https://github.com/YOUR-USERNAME/network-ping-tool.git
   ```

2. Navigate to project root:

   ```bash
   cd network-ping-tool
   ```

3. Start the application:

   ```bash
   python ping_tool.py
   ```

## 🇷🇺 Русский

Продвинутая графическая утилита для диагностики сетевых соединений. Позволяет проверять доступность хостов в реальном времени, отслеживать статистику задержек и потерь пакетов, вести журнал проверок и экспортировать логи.

### 🚀 Возможности

- **Многопоточность и мгновенная остановка 🧵**: Проверки выполняются в фоновом потоке (`threading.Thread`) с использованием `threading.Event()`, поэтому остановка цикла происходит сразу, без ожидания следующего интервала.
- **Бесконечный цикл, интервал и оповещения 🔄**: Непрерывный мониторинг с настраиваемым интервалом (`Spinbox`) и потокобезопасным звуковым сигналом при смене статуса (`Онлайн ⇄ Оффлайн`).
- **Живая статистика и экспорт лога 📈**: В реальном времени считает отправленные пакеты, процент потерь и задержки `Min / Avg / Max` в `ms`, а также записывает журнал проверок с возможностью сохранения в `.txt` или `.csv`.
- **Вкладки истории и частоты 📊**: Сохраняет запросы в `ping_history.txt` и выводит топ-10 последних и топ-10 самых частых хостов с выбором по двойному клику.
- **Кроссплатформенный парсинг (RegEx) 🌍**: Автоматически подбирает параметры `ping` под Windows и Unix-системы и извлекает время отклика (`ms`) с помощью регулярных выражений (`re`).
- **Панель быстрых пресетов ⚡**: Кнопки быстрого выбора для базовых целей (`Localhost`, `Router (GW)`, `Google DNS`).

### 🛠️ Технологии

- **Графика**: Python Tkinter (тема `clam`, `ttk.Notebook`, `Spinbox`, `Text`, `filedialog`)
- **Потоки и процессы**: `threading` (`Event`) и `subprocess` со скрытием окна консоли (`STARTF_USESHOWWINDOW`) в Windows
- **Парсинг и время**: модуль `re` для разбора задержек и `datetime` для меток времени и экспорта

### 📦 Установка и запуск

#### Запуск из исходного кода

Требуется только установленный Python 3.x. Сторонние библиотеки не используются, устанавливать пакеты через `pip` не нужно.

1. Клонируйте репозиторий:

   ```bash
   git clone https://github.com/YOUR-USERNAME/network-ping-tool.git
   ```

2. Перейдите в папку проекта:

   ```bash
   cd network-ping-tool
   ```

3. Запустите сетевой монитор:

   ```bash
   python ping_tool.py
   ```

## 🇺🇦 Українська

Просунута графічна утиліта для діагностики мережевих з'єднань. Дозволяє перевіряти доступність хостів у реальному часі, відстежувати статистику затримок і втрат пакетів, вести журнал перевірок та експортувати логи.

### 🚀 Можливості

- **Багатопотоковість та миттєва зупинка 🧵**: Перевірки виконуються у фоновому потоці (`threading.Thread`) із використанням `threading.Event()`, тому зупинка циклу відбувається одразу, без очікування наступного інтервалу.
- **Нескінченний цикл, інтервал та сповіщення 🔄**: Безперервний моніторинг із налаштовуваним інтервалом (`Spinbox`) та потокобезпечним звуковим сигналом при зміні статусу (`Онлайн ⇄ Офлайн`).
- **Жива статистика та експорт логу 📈**: У реальному часі рахує надіслані пакети, відсоток втрат та затримки `Min / Avg / Max` у `ms`, а також веде журнал перевірок зі збереженням у `.txt` або `.csv`.
- **Вкладки історії та частоти 📊**: Зберігає запити у `ping_history.txt` та виводить топ-10 останніх і топ-10 найчастіших хостів із вибором подвійним кліком.
- **Кросплатформений парсинг (RegEx) 🌍**: Автоматично підбирає параметри `ping` під Windows і Unix-системи та витягує час відгуку (`ms`) за допомогою регулярних виразів (`re`).
- **Панель швидких пресетів ⚡**: Кнопки швидкого вибору для базових цілей (`Localhost`, `Router (GW)`, `Google DNS`).

### 🛠️ Технології

- **Графіка**: Python Tkinter (тема `clam`, `ttk.Notebook`, `Spinbox`, `Text`, `filedialog`)
- **Потоки та процеси**: `threading` (`Event`) та `subprocess` із приховуванням вікна консолі (`STARTF_USESHOWWINDOW`) у Windows
- **Парсинг і час**: модуль `re` для розбору затримок та `datetime` для міток часу й експорту

### 📦 Встановлення та запуск

#### Запуск із вихідного коду

Потрібен лише встановлений Python 3.x. Сторонні бібліотеки не використовуються, встановлювати пакети через `pip` не потрібно.

1. Клонуйте репозиторій:

   ```bash
   git clone https://github.com/YOUR-USERNAME/network-ping-tool.git
   ```

2. Перейдіть до папки проєкту:

   ```bash
   cd network-ping-tool
   ```

3. Запустіть мережевий монітор:

   ```bash
   python ping_tool.py
   ```

   
