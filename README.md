# 🏠 Smart Home Energy Monitoring System

## 📌 Overview

The Smart Home Energy Monitoring System is an IoT-based application that monitors electricity consumption in real time. It simulates voltage and current readings, calculates power and energy usage, estimates electricity cost, and displays results on an interactive dashboard.

This project is built using Python simulation and does not require real hardware or datasets.

---

## 🎯 Problem Statement

Electricity wastage increases bills and affects energy efficiency. Continuous monitoring helps users understand consumption patterns and reduce unnecessary usage.

This project provides:

* Real-time energy monitoring
* Power and energy calculation
* Cost estimation
* High consumption alerts
* Dashboard visualization
* CSV logging

---

## 🛠 Technologies Used

* Python
* Streamlit
* Pandas
* Matplotlib
* NumPy
* Git & GitHub

---

## 📡 IoT Concepts Used

* Sensor Simulation
* Real-Time Monitoring
* Energy Analytics
* Alert Generation
* Dashboard Visualization
* Data Logging

---

## 📂 Project Structure

```text
Smart_Home_Energy_Monitoring_System
│
├── code
│      energy_monitor.py
│
├── data
│      energy_logs.csv
│
├── ui
│
├── main.py
├── README.md
├── requirements.txt
└── .gitignore
```

---

## ✨ Features

✅ Voltage Monitoring

✅ Current Monitoring

✅ Power Calculation

✅ Energy Consumption Calculation

✅ Electricity Cost Estimation

✅ High Consumption Alerts

✅ CSV Logging

✅ Interactive Dashboard

---

## 🔄 Workflow

```text
Voltage & Current
        ↓
Power Calculation
        ↓
Energy Calculation
        ↓
Cost Estimation
        ↓
Alert Generation
        ↓
CSV Logging
        ↓
Dashboard Visualization
```

---

## ⚡ Formula Used

Power:

```text
Power (W) = Voltage × Current
```

Energy:

```text
Energy (kWh) = Power × Time
```

Cost:

```text
Cost = Energy × Rate per kWh
```

---

## 🚀 Installation

```bash
git clone https://github.com/YOUR_USERNAME/Smart-Home-Energy-Monitoring-System.git
cd Smart-Home-Energy-Monitoring-System

python -m venv venv
venv\Scripts\activate

pip install -r requirements.txt
```

---

## ▶ Run the Project

### Run Energy Simulation

```bash
cd code
python energy_monitor.py
```

### Run Dashboard

Open another terminal:

```bash
streamlit run main.py
```

Dashboard URL:

```text
http://localhost:8501
```

---

## 📊 Sample Output

```text
Voltage      : 230 V
Current      : 4.25 A
Power        : 977.5 W
Energy Used  : 0.0014 kWh
Cost         : ₹0.01
Alert        : Normal ✅
```

---

## 📁 Data Logging

Logs are automatically stored in:

```text
data/energy_logs.csv
```

No external dataset is required.

---

## 📷 Screenshots to Add

Store screenshots in the `ui/` folder:

* Dashboard Screenshot
* Power Graph
* Energy Graph
* Cost Graph
* Alert Screenshot
* CSV File Screenshot
* GitHub Repository Screenshot

---

## 🌍 Real-World Applications

* Smart Homes
* Commercial Buildings
* Hostels
* Energy Management
* Solar Energy Systems
* Building Automation

---

## 🔮 Future Improvements

* ESP32 Integration
* MQTT Support
* Blynk Dashboard
* Home Assistant Integration
* Solar Monitoring
* AI-Based Energy Prediction

---

## 📚 Learning Outcomes

Through this project, I learned:

* IoT Concepts
* Energy Analytics
* Dashboard Development
* Data Logging
* Git & GitHub

---

## 👨‍💻 Author

**Neethu**

IoT | Python | Smart Energy Systems | Automation

---

⭐ If you like this project, give it a star!
