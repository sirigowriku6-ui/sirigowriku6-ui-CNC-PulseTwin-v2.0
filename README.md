# CNC PulseTwin v2.0 — Smart Digital Twin for CNC Machines

![Python](https://img.shields.io/badge/Python-3.11-blue)
![Flask](https://img.shields.io/badge/Flask-Backend-green)
![AWS](https://img.shields.io/badge/Deployed%20on-AWS%20Amplify-orange)
![Hackathon](https://img.shields.io/badge/Hackathon-Project-purple)
![Status](https://img.shields.io/badge/Status-Live-success)

**Live Demo:** https://cnc-pulsetwin-model.amplify.app/
**GitHub Repo:** CNC-PulseTwin-v2.0
**Built for:** Hackathon — Industry 4.0 / Smart Manufacturing

---

## 1. What is this Project?

**CNC PulseTwin v2.0** is a **Smart Digital Twin Dashboard** for CNC machines.

In a real factory, a CNC machine is a physical machine. A **Digital Twin** is its live digital copy on screen. Whatever happens in the machine — speed, heat, vibration, power — you can see it live on this dashboard.

This project helps factory managers, operators, and engineers to:
- Watch machines live without going to the shop floor
- Detect problems before the machine breaks
- Save maintenance cost, downtime, and energy
- Improve production and OEE (Overall Equipment Effectiveness)

It is built as a Hackathon prototype to show how **Industry 4.0, IoT, AI and Digital Twin** can work together.

---

## 2. Architecture

![Architecture](architecture.gif)

> Architecture GIF was created using **Python PIL (Pillow)**.
> It shows how data flows from CNC Machine → Python Backend → Live Dashboard → User.

### Data Flow:

**Step by step:**
1. CNC machine sensors generate data like spindle speed, temperature, vibration, power.
2. Python Flask backend creates / processes this telemetry data.
3. Frontend fetches new data every 1 second from `/api/telemetry`.
4. Charts update live without refreshing the page.
5. AI logic analyses vibration and temperature and shows predictive alerts.

---

## 3. How This Project Was Built

### 3.1 Python — For Coding
The complete backend logic is written in **Python**.
- Flask is used to create the web server.
- Python generates live telemetry data.
- Python handles API routes, JSON responses, and server logic.
- All calculations for health, OEE, and sensor values are done in Python.

### 3.2 Python PIL (Pillow) — For Architecture GIF
The **Architecture GIF** in this README was created using **Python PIL / Pillow**.
- PIL was used to draw the architecture diagram.
- Multiple frames were created and combined into an animated GIF.
- It shows the full system flow in a visual way for presentation and LinkedIn.

File: `architecture.gif`

### 3.3 Antigravity — For Coding
The project was coded with the help of **Antigravity (Google's AI Coding Agent)**.
- Antigravity helped in building the dashboard UI.
- It helped in writing Python Flask backend code.
- It helped in connecting frontend charts with Python API.
- It helped in debugging and deploying the project faster.

### 3.4 AWS Amplify — For Deployment
The project is deployed on **AWS Amplify**.
- Code is hosted on GitHub.
- AWS Amplify automatically builds and deploys the frontend.
- Live public link: https://cnc-pulsetwin-model.amplify.app/
- Any new commit on GitHub automatically redeploys on AWS.

---

## 4. What Does The Project Include?

| File / Folder | What It Does |
| --- | --- |
| `app.py` | Main Python file. Flask server + live telemetry API + dashboard HTML |
| `requirements.txt` | List of Python libraries needed. Example: `Flask==3.0.0` |
| `README.md` | This detailed project documentation |
| `architecture.gif` | Animated architecture diagram made with Python PIL |
| `live-graphs.html` | Extra page for live graphs demo (if used) |
| `index.html` | Static version of dashboard for AWS Amplify |

---

## 5. Live Demo — Full Explanation of Each Section

Open: https://cnc-pulsetwin-model.amplify.app/

### 5.1 Sidebar (Left Side)
Dark navigation panel on the left.

| Menu | Function |
| --- | --- |
| **Dashboard** | Main live overview page — currently open |
| **Machines** | List and status of all CNC machines |
| **Analytics** | Detailed charts and performance analytics |
| **Maintenance** | Maintenance schedules and service history |
| **Production** | Production output, targets, and shifts |
| **Quality** | Product quality, defects, and inspection |
| **Alerts** | All warnings and critical alerts in one place |
| **Settings** | Dashboard settings, machine config, user preferences |

### 5.2 Top Bar
Top search and status bar.

| Element | Function |
| --- | --- |
| **Search Bar** | Search machines, alerts, e.g. `CNC-002` |
| **● LIVE Badge** | Shows dashboard is live and updating every second |
| **Bell Icon 🔔** | Shows new alerts and notifications |
| **Avatar D** | Logged-in user profile |

### 5.3 Title Section
- **Manufacturing Dashboard** — Main heading
- **Real-time monitoring of CNC operations** — Tells user this is live factory monitoring
- **Last updated: Just now** — Shows data is fresh, updates every second

### 5.4 KPI Cards — Top 4 Cards

| Card | What It Shows | Function |
| --- | --- | --- |
| **Machine Health - 94%** | Overall health of machines | If health drops, machine needs attention. Green = Healthy. Shows `▲ 2.4% vs last week` = improvement |
| **Spindle Speed - 8250 RPM** | How fast spindle is rotating | Target is 8500 RPM. If too high/low, cutting quality drops |
| **Temperature - 68.4°C** | Spindle / machine temperature | Normal range. If too high, it means overheating, coolant issue |
| **OEE - 87.2%** | Overall Equipment Effectiveness | Measures Availability + Performance + Quality. Higher = factory is efficient. Shows `▲ 1.8% vs yesterday` |

These 4 cards update live every second from Python API.

### 5.5 Live Machine Telemetry — LIVE GRAPHS
This is the most important part. 4 live graphs updating every second.

| Graph | Function | Normal Value |
| --- | --- | --- |
| **Spindle Speed (RPM)** | Shows live spindle rotation speed. Helps detect tool wear, overload | 8200 - 8600 RPM |
| **Temperature (°C)** | Shows live machine temperature. Helps detect overheating, coolant failure | 62 - 72°C |
| **Vibration (mm/s)** | Shows live vibration. High vibration = bearing wear, loose tool, imbalance | 1.0 - 2.5 mm/s |
| **Power Consumption (kW)** | Shows live power usage. Helps find energy waste, idle power loss | 3.0 - 4.5 kW |

**How it works:**
Frontend calls Python API `/api/telemetry` every 1 second → Python returns new random realistic sensor values → Chart.js adds new point and removes old point → Graph keeps moving like a real machine.

### 5.6 Production Overview
- **Output vs Target — Last 12 Hours**
- Bar chart comparing how much was actually produced vs target.
- Helps manager see if production is on track or lagging.

### 5.7 Downtime by Cause
- **Doughnut chart — Last 7 days**
- Shows why machines stopped:
    - Maintenance
    - Tool Change
    - Setup
    - Breakdown
    - Other
- Helps reduce biggest downtime reason.

### 5.8 Machine Status
Shows 4 active machines:

| Machine | Status | Meaning |
| --- | --- | --- |
| **CNC-001** | Running - 92% | Working normally |
| **CNC-002** | Maintenance - 76% | Under maintenance, needs spindle service |
| **CNC-003** | Running - 88% | Working normally |
| **CNC-004** | Idle - 64% | Machine is ON but not producing, waiting for job |

Progress bar = machine utilization / health.

### 5.9 AI-Powered Insights
Predictive AI suggestions:

1. **⚠ Spindle Bearing Wear Detected**
      - CNC-002 vibration increased 23%.
      - Action: Schedule maintenance within 48 hours.
      - Prevents sudden breakdown.

2. **✓ Tool Life Optimization**
      - Current tool can run 12 more hours.
      - Efficiency +8%.
      - Prevents early tool change and saves money.

3. **📊 Energy Saving Opportunity**
      - Reduce idle power by 15% during shift changes.
      - Save ~$2,400/month.
      - Helps factory save electricity cost.

### 5.10 Upcoming Maintenance
Shows next maintenance tasks:

| Task | When | Priority |
| --- | --- | --- |
| **CNC-002 - Spindle Service** | In 2 days | High |
| **CNC-001 - Coolant Change** | In 4 days | Medium |

This prevents unplanned breakdowns.

---

## 6. Tech Stack

| Layer | Technology |
| --- | --- |
| **Backend** | Python, Flask |
| **Frontend** | HTML, CSS, JavaScript |
| **Charts** | Chart.js |
| **GIF Creation** | Python PIL (Pillow) |
| **Coding Assistant** | Antigravity |
| **Deployment** | AWS Amplify |
| **Version Control** | GitHub |
| **API Format** | JSON / REST API |

---

## 7. Python API — How Live Data Works

### Endpoint:

### Example Response:
```json
{
  "spindle": 8350,
  "temperature": 68.4,
  "vibration": 1.85,
  "power": 3.6,
  "health": 94,
  "oee": 87.2
}
fetch('/api/telemetry')
  .then(res => res.json())
  .then(data => updateCharts(data))
pip install -r requirements.txt
python app.py
http://127.0.0.1:5000
https://cnc-pulsetwin-model.amplify.app/

---

### After pasting:

1. Change `[Your Name]` to your real name
2. Add your LinkedIn link
3. If you have `architecture.gif`, upload it to repo — otherwise the image will show broken, that is okay for now

Tell me **“README done”** and I will give you the **LinkedIn post text** that matches this README exactly.
