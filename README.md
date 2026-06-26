# Agentic SOC

An AI-powered Security Operations Center (SOC) workflow built with LangGraph, Ollama, ChromaDB, and Google Workspace APIs. The agent autonomously reads security alerts, classifies severity, stores incident reports, and dispatches email notifications — running entirely on a local LLM stack without paid API dependencies.

---

## Features

- **Agentic Workflow** — LangGraph-powered agent with stateful decision making
- **Google Sheets Integration** — Reads incoming alerts and writes structured incident reports
- **Local LLM Analysis** — Uses Ollama (llama3.2:3b) for severity classification and action recommendation
- **Gmail Notifications** — Automatically dispatches email alerts for HIGH severity incidents
- **ChromaDB Memory** — Persistent memory layer to prevent duplicate alert processing
- **FastAPI Endpoint** — REST API interface to trigger the agent programmatically

---

## Tech Stack

| Component | Tool |
|---|---|
| Agent Framework | LangGraph + LangChain |
| LLM | Ollama (llama3.2:3b) |
| Google Workspace | Sheets API, Drive API, Gmail SMTP |
| Memory | ChromaDB + sentence-transformers |
| Backend | FastAPI + Uvicorn |
| Authentication | Google Service Account |

---

## Project Structure

```
AI-SOC-Workflow/
├── credentials.json       # Google Service Account key (excluded from version control)
├── sheets_tool.py         # Google Sheets read/write operations
├── gmail_tool.py          # Gmail SMTP notification handler
├── memory_tool.py         # ChromaDB memory and duplicate detection
├── agent.py               # LangGraph SOC agent core logic
├── main.py                # FastAPI server and endpoints
├── generate_alerts.py     # Utility script for generating test alert data
├── soc_memory/            # ChromaDB persistent storage (auto-generated)
└── requirements.txt       # Python dependencies
```

---

## Agent Workflow

```
Alerts ingested via Google Sheet (Sheet1)
                |
        Agent reads all alerts
                |
        For each alert:
                |
        +-------+--------+
        |                |
   Already in        Not in
   ChromaDB?         ChromaDB?
        |                |
      Skip           LLM analyses alert
                         |
                 Classify: HIGH / MEDIUM / LOW
                         |
               Write incident to Incidents tab
                         |
               Store alert in ChromaDB memory
                         |
                  HIGH severity?
                    |       |
                   Yes      No
                    |       |
             Send Gmail    Done
            notification
```

---

## Setup Instructions

### Prerequisites

- Python 3.10 or higher
- [Ollama](https://ollama.com) installed and running locally
- A Google account with Google Cloud Console access

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/AI-SOC-Workflow.git
cd AI-SOC-Workflow
```

### 2. Create and Activate Virtual Environment

```bash
python -m venv venv

# Windows
venv\Scripts\activate

# Mac/Linux
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Pull the Ollama Model

```bash
ollama pull llama3.2:3b
```

### 5. Google Cloud Setup

1. Create a new project in [Google Cloud Console](https://console.cloud.google.com)
2. Enable the following APIs: **Gmail API**, **Google Sheets API**, **Google Drive API**
3. Navigate to **APIs & Services > Credentials**
4. Create a **Service Account** and download the key as `credentials.json`
5. Place `credentials.json` in the project root directory

### 6. Google Sheet Setup

1. Create a new Google Sheet with two tabs:
   - **Sheet1** — Incoming alerts with headers: `Alert ID | Type | Source IP | Description | Status`
   - **Incidents** — Processed incidents with headers: `Alert ID | Severity | Summary | Action`
2. Share the sheet with your service account email address (Editor access)
3. Copy the Sheet ID from the URL and update `sheets_tool.py`:

```python
SHEET_ID = "your_sheet_id_here"
```

### 7. Gmail SMTP Setup

1. Enable **2-Step Verification** on the sender Gmail account
2. Generate an **App Password** via Google Account > Security > App Passwords
3. Update `gmail_tool.py` with your credentials:

```python
SENDER_EMAIL = "your.sender@gmail.com"
SENDER_APP_PASSWORD = "your_16_char_app_password"
RECEIVER_EMAIL = "your.receiver@gmail.com"
```

---

## Running the Project

### Start Ollama Server

```bash
ollama serve
```

### Generate Test Alerts (Optional)

```bash
python generate_alerts.py
```

### Run Agent Directly

```bash
python agent.py
```

### Run via FastAPI

```bash
uvicorn main:api --reload
```

Access the API at:
- `http://127.0.0.1:8000` — Health check
- `http://127.0.0.1:8000/docs` — Swagger UI to trigger the agent

---

## Dependencies

```
langchain
langgraph
langchain-ollama
google-api-python-client
google-auth
chromadb
fastapi
uvicorn
sentence-transformers
```

---

## Security Notes

- `credentials.json` must never be committed to version control
- Ensure `.gitignore` includes all sensitive files before pushing

### Recommended .gitignore

```
credentials.json
soc_memory/
venv/
__pycache__/
*.pyc
```

---

## Future Improvements

- Real dataset support (CICIDS 2017 / Kaggle intrusion detection datasets)
- Incident dashboard for visualizing alert trends
- Rule-based severity classification alongside LLM analysis
- Slack notification integration
- Scheduled agent execution via cron or task scheduler

---

## Author

Developed by Raj as a hands-on project at the intersection of AI engineering and cybersecurity, combining LangGraph agentic workflows with Google Workspace integration and local LLM inference.