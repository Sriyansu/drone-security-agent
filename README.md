# 🚁 Drone Security Analyst Agent

### AI-Powered Property Monitoring & Security Intelligence System

An intelligent drone monitoring platform that processes simulated aerial surveillance data, correlates video-frame metadata with drone telemetry, detects potentially suspicious activities, and provides AI-assisted security analysis through a conversational interface.

<p align="center">
  <a href="https://drone-security-agent-mvhdc4kqx2yqws3hk35eyy.streamlit.app/">
    <strong>🚀 Live Demo</strong>
  </a>
  &nbsp; • &nbsp;
  <a href="https://github.com/Sriyansu/drone-security-agent">
    <strong>📂 Source Code</strong>
  </a>
</p>

---

## 📌 Overview

Traditional surveillance systems generate large amounts of monitoring data, making it difficult to identify relevant activities and investigate security events efficiently.

**Drone Security Analyst Agent** addresses this challenge by combining drone activity indexing, structured database storage, rule-based security alerting, and an LLM-powered conversational interface.

The system processes drone frame metadata alongside telemetry information, stores the resulting events in SQLite, identifies security-related patterns, and allows users to query surveillance activity using natural language.

## ✨ Key Features

- **Drone Event Processing:** Combines video-frame metadata with telemetry data to create structured monitoring events.
- **Intelligent Event Indexing:** Stores drone observations in an SQLite database for efficient retrieval.
- **Object-Based Search:** Retrieves surveillance records based on detected objects such as persons, trucks, and vans.
- **Time-Based Search:** Filters recorded activities within a specified time interval.
- **Security Alert Generation:** Identifies potentially suspicious patterns, including prolonged person presence.
- **AI Security Assistant:** Uses an Ollama-based LLM integration to answer natural-language questions about drone activity.
- **Interactive Dashboard:** Displays monitoring metrics, security alerts, and activity logs through Streamlit.

## 🏗️ System Architecture

```mermaid
flowchart TD
    A["Drone Video Frame Metadata"] --> C["Event Processor"]
    B["Drone Telemetry Data"] --> C
    C --> D["Combined Monitoring Events"]
    D --> E["SQLite Database"]
    E --> F["Frame Indexing & Search"]
    F --> G["Security Alert Engine"]
    F --> H["LLM Engine (Ollama)"]
    G --> I["Streamlit Dashboard"]
    H --> I
    I --> J["Security Insights & Activity Logs"]
    I --> K["Natural Language Q&A"]
```

### Processing Workflow

1. **Data Input:** Receives simulated drone video-frame metadata and telemetry information.
2. **Event Correlation:** Combines frame observations with corresponding telemetry information.
3. **Database Indexing:** Stores timestamps, locations, altitude, descriptions, and detected objects in SQLite.
4. **Event Retrieval:** Supports searching by object type and time interval.
5. **Security Analysis:** Evaluates recorded activities and generates security alerts.
6. **AI-Assisted Investigation:** Uses an LLM interface to answer questions about recorded surveillance events.
7. **Visualization:** Presents monitoring statistics, alerts, and activity logs in an interactive dashboard.

## 🖥️ Dashboard Preview

The Streamlit dashboard provides a centralized interface for monitoring drone surveillance activity.

### System Monitoring

Displays key operational metrics:

| Metric | Demo Result |
|---|---:|
| Frames Processed | 8 |
| Unique Object Types | 3 |
| Security Alerts | 1 |

### Detected Objects

The demonstration dataset includes:

- Person
- Truck
- Van

### Security Alerts

The dashboard demonstrates a **Prolonged Person Presence – Medium** severity alert.

Each alert provides information about its type, severity, location, start time, end time, and reason.

### AI Security Assistant

Users can ask natural-language questions such as:

- Were there any security alerts?
- Which objects were detected?
- What activities occurred near the main gate?
- Were there any suspicious observations?

The answers depend on the available indexed monitoring data and configured LLM.

## 🛠️ Technology Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Dashboard | Streamlit |
| Database | SQLite |
| AI / LLM Integration | Ollama |
| Data Processing | Pandas |
| Testing | Pytest |
| Version Control | Git, GitHub |

## 📁 Project Structure

```text
drone-security-agent/
│
├── agent/
│   ├── __init__.py
│   ├── security_agent.py
│   ├── event_processor.py
│   ├── llm_engine.py
│   ├── run_indexing.py
│   ├── run_alerts.py
│   ├── run_processor.py
│   └── run_indexing.py
│
├── alerts/
│   ├── __init__.py
│   └── alert_engine.py
│
├── data/
│   ├── init.py
│   ├── simulated_data.py
│   └── telemetry.py
│
├── database/
│   └── frame_index.py
│
├── tests/
│   └── test_database.py
│
├── app.py
├── requirements.txt
└── .gitignore
```

## ⚙️ Installation & Setup

### 1. Clone the repository

```bash
git clone https://github.com/Sriyansu/drone-security-agent.git

cd drone-security-agent
```

### 2. Create a virtual environment

```bash
python3 -m venv .venv
```

Activate it:

**macOS / Linux**

```bash
source .venv/bin/activate
```

**Windows**

```bash
.venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Ollama

Install Ollama and download the LLM configured in `agent/llm_engine.py`.

Start the Ollama service and ensure it is accessible to the application.

### 5. Initialize and index drone events

```bash
python -m agent.run_indexing
```

This processes the simulated drone data, combines frame metadata with telemetry, and populates the SQLite database.

### 6. Launch the dashboard

```bash
streamlit run app.py
```

Open the local URL displayed in your terminal to access the dashboard.

## 🗄️ Database Design

The application uses SQLite to maintain structured drone surveillance records.

### Table 1: frames

Stores information about individual drone observations.

| Column | Description |
|---|---|
| timestamp | Unique frame timestamp (Primary Key) |
| location | Drone monitoring location |
| altitude | Recorded altitude |
| description | Frame activity description |

### Table 2: frame_objects

Stores objects associated with individual frames.

| Column | Description |
|---|---|
| id | Unique record identifier |
