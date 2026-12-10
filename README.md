# Real-Time Healthcare IoT Monitoring System

A lightweight, real-time patient health monitoring dashboard built with **Python (Flask)**, **HTML/JavaScript**, and a simulated IoT sensor script. It tracks vital signs, displays live updates on a web interface, and triggers automated health alerts.

## Features
* **Live Vital Tracking:** Monitors Heart Rate (BPM), Blood Oxygen Saturation (SpO2 %), and Body Temperature (°C) with updates every 2 seconds.
* **Automated Health Alerts:** Flags abnormal readings in real time:
  * **High Heart Rate:** `> 100 BPM`
  * **Low SpO2:** `< 95%`
  * **High Temperature:** `> 38.0 °C`
* **Device Status Indicator:** Tracks whether the IoT sensor is currently `ONLINE` or `OFFLINE`.
* **IoT Device Simulator:** Includes a Python script that generates realistic vital sign readings and sends them via HTTP POST requests every 3 seconds.

## Project Structure
```text
├── app.py                  # Flask backend server & REST API endpoints
├── sensor_simulator.py     # Simulated IoT device sending vital data
└── templates/
    └── dashboard.html      # Frontend web dashboard
```

## Prerequisites
* Python 3.x
* `flask` and `requests` libraries

Install the required dependencies:
```bash
pip install flask requests
```

## How to Run

1. **Start the Flask Server:**
   Open a terminal in the project folder and run:
   ```bash
   python app.py
   ```
   The server will start at `http://127.0.0.1:5000/`.

2. **Start the IoT Sensor Simulator:**
   Open a **second terminal** in the same folder and run:
   ```bash
   python sensor_simulator.py
   ```

3. **View the Dashboard:**
   Open your browser and go to `http://127.0.0.1:5000/` to see live patient metrics and alerts.

## API Endpoints

| Method | Endpoint | Description |
| :--- | :--- | :--- |
| `GET` | `/` | Renders the main HTML monitoring dashboard. |
| `POST` | `/update` | Receives JSON vital data (`heart_rate`, `spo2`, `temperature`) from the IoT device. |
| `GET` | `/data` | Returns the latest patient readings and device status as JSON. |
| `GET` | `/alerts` | Evaluates current vitals and returns a JSON list of active health alerts. |
