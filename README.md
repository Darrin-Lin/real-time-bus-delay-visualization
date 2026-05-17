# 🚉 Real Time Bus Delay Visualization for Interweaving Route Networks

A Django-based application that simulates interweaving bus routes, calculates real network propagation delays versus apparent traffic delays, and visualizes them on an interactive, real-time Leaflet.js dashboard.

This system is built using a decoupled **MQTT-like Pub/Sub architecture**:
* 🚌 **Publisher (Buses)**: Emits raw telemetry coordinates and active transit/paused statuses.
* 🖥️ **Broker (Django Backend)**: Consumes raw telemetry, calculates real-time propagation delays, predicts ETAs, and re-publishes to processed topics.
* 💻 **Subscriber (Leaflet Frontend)**: Subscribes to processed telemetry and renders a premium dark-themed live dashboard.

---

## 🚀 Quick Start Guide (Multi-Platform Setup)

Follow these steps to set up and run the simulator on **macOS**, **Linux**, or **Windows**.

### Step 1: Open Your Terminal / Command Line
* **macOS**: Press `Command (⌘) + Spacebar`, type `Terminal`, and press `Enter`.
* **Linux**: Open your terminal.
* **Windows**: Press `Win + R`, type `cmd` (or `powershell`), and press `Enter`.

### Step 2: Navigate to the Project Folder
Type `cd` followed by a space, then drag and drop the project folder (`real-time-bus-delay-visualization`) into your terminal window, and press `Enter`.
*(Alternatively, type the folder path manually).*

### Step 3: Set Up the Environment
Choose the setup commands corresponding to your operating system:

#### 🍎 macOS / 🐧 Linux
1. Create a virtual environment:
   ```bash
   python3 -m venv venv
   ```
2. Activate the environment:
   ```bash
   source venv/bin/activate
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

#### 🪟 Windows (Command Prompt / CMD)
1. Create a virtual environment:
   ```cmd
   python -m venv venv
   ```
2. Activate the environment:
   ```cmd
   venv\Scripts\activate
   ```
3. Install dependencies:
   ```cmd
   pip install -r requirements.txt
   ```

#### 🪟 Windows (PowerShell)
1. Create a virtual environment:
   ```powershell
   python -m venv venv
   ```
2. Activate the environment:
   ```powershell
   .\venv\Scripts\Activate.ps1
   ```
3. Install dependencies:
   ```powershell
   pip install -r requirements.txt
   ```

---

### Step 4: Run the Application (All Platforms)

Once your virtual environment is active and dependencies are installed, execute these final commands in your terminal:

1. Run database initialization:
   ```bash
   python manage.py migrate
   ```
2. Start the developer server:
   ```bash
   python manage.py runserver
   ```
3. Open your browser and navigate to:
   👉 **[http://localhost:8000/](http://localhost:8000/)**

---

## 🎮 Interactive Features to Explore

* **🚉 Live Station Board**: Click any stop marker on the map (e.g. **MRT Gongguan Station**). A premium glassmorphic panel will slide open on the **top-left**, showing multi-route schedules, arrival countdowns, and delay statuses concurrently.
* **🔍 Hover Tooltips**: Glide your mouse over any stop marker to inspect dynamic tooltips showing upcoming bus arrival estimates and accumulated delays.
* **📟 MQTT Telemetry Console**: Scroll the console on the **bottom-left** to inspect live logs streaming directly from the simulated MQTT Broker process (connected clients, topics, and route blockages).
* **🛑 Empty Map Area Click**: Click anywhere on the empty map background to close the active selection panel.
* **👋 Safe Shutdown**: When done, click into the Terminal window and press `Control + C` to safely close the server.

---

## 📂 Project Structure

```text
real-time-bus-delay-visualization/
├── manage.py                          # Django management script
├── requirements.txt                   # Python dependencies
├── transit_project/                   # Django project configuration
│   ├── __init__.py
│   ├── settings.py                    # Django settings
│   ├── urls.py                        # Project URL routing
│   ├── wsgi.py                        # WSGI application
│   └── asgi.py                        # ASGI application
├── transit_app/                       # Django application
│   ├── __init__.py
│   ├── apps.py
│   ├── models.py
│   ├── admin.py
│   ├── tests.py
│   ├── views.py                       # Core MQTT-like Broker & simulation logic
│   ├── urls.py                        # App URL routing
│   └── templates/
│       └── map.html                   # Subscriber dashboard (Leaflet UI)
└── Requirements.md                    # Original specification
```

---

## 🔑 Key Backend Components

### 1. `views.py` (Broker & Publisher Engine)
Contains the core MQTT broker simulation and route processing state:
* **SimpleMQTTBroker**: A fast, in-memory MQTT-like broker supporting topic wildcard matching (e.g. `processed/stop/+/+`), subscriber registry, and dynamic logging.
* **360-second LERP Telemetry**: Buses glide smoothly between segments using Linear Interpolation (LERP) rather than teleporting.
* **Station Boarding Pauses**: Each stop segment takes 6 ticks (4 ticks transiting + 2 ticks paused at the station with a `PAUSED: {Stop Name}` status).
* **Terminal Disappearance & Re-spawn**: Buses cleanly disappear upon reaching the terminal stop (deregistering from the broker) and automatically re-spawn at the starting stop when the 360-second cycle wraps back to 0.

### 2. `urls.py`
Routes configuration:
* `/`: Home page serving the Subscriber telemetry map.
* `/debug`: Standard JSON telemetry exporter.
* `/mqtt/logs`: Endpoint returning the broker's live publish/subscribe logs.

---

## 📊 Delay Metrics & Telemetry Equations

Three delay metrics are calculated in real-time by the Broker per active bus:

1. **Total Apparent Delay ($D_{total}$)**: The absolute time delta between the scheduled and actual position of a bus.
2. **Real Network Propagation Delay ($D_{net}$)**: Time blocked solely due to physical infrastructure dependency (e.g., another bus occupying the berth ahead).
3. **Residual Traffic Delay ($D_{traffic}$)**: Background environmental congestion.
   $$D_{traffic} = D_{total} - D_{net}$$

During the incident phase:
* **Lead Bus**: Experiences background traffic delay ($D_{total} = D_{traffic}$, $D_{net} = 0$).
* **Trailing Bus**: Accumulates network propagation delay ($D_{net}$) as it is blocked by the lead bus.

---

## 📍 Spatial Graph Nodes

### NTNU Axis Core Coordinates
* **MAIN_CAMPUS** `[25.0263, 121.5275]`: Heping E. Rd (Route 278 Starting Terminal)
* **GUTING_STN** `[25.0263, 121.5228]`: Heping-Roosevelt Intersection
* **GONGGUAN_STN** `[25.0131, 121.5341]`: Shared Corridor Congestion Node
* **GONGGUAN_CAMPUS** `[25.0078, 121.5368]`: NTNU Gongguan Campus Terminal

### Active Routes
* **Route 278 (52 stops)**: Runs along Roosevelt Road interweaving with Route 606.
* **Route 606 (54 stops)**: Runs from Wanfang Community to Shilin/Tianmu.
