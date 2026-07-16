# 🤖 AI Multi-Agent Chat System with Chart Visualization

## 📌 Project Overview

This project is a **Multi-Agent AI System** built using FastAPI that can:

* Answer user queries using a local LLM (LLaMA + Gemma)
* Generate **dynamic charts (Bar / Line)** based on database data
* Store chat history and token usage in MySQL
* Route requests intelligently using an orchestrator

---

## 🚀 Features

* 🧠 **Multi-Agent Architecture**

  * LLaMA Agent → Handles text responses
  * Gemma Agent → Generates chart data 

* 📊 **Dynamic Chart Rendering**

  * Supports **Bar Chart** and **Line Chart**
  * Uses real data from database

* 🗄️ **Database Integration (MySQL)**

  * Stores chat history
  * Tracks response token usage
  
* ⚡ **FastAPI Backend**

  * High-performance async API
* 💻 **Frontend (JavaScript)**

  * Interactive chat UI
  * Chart rendering using Chart.js

---

## 🏗️ Project Structure

```
Multi_agent(Project)/
│
├── ai_engine/
│   ├── main.py              # FastAPI entry point
│   ├── orchestrator.py      # Routes requests to agents
│   ├── db.py                # Database connection & queries
│   ├── agents/
│   │   ├── llama_agent.py   # LLM API integration
│   │   ├── gemma_agent.py   # Chart agent
│
├── static/
│   ├── script.js            # Frontend logic
│
├── templates/
│   ├── index.html           # UI
│
├── README.md                # Project documentation
```

---

## ⚙️ Installation

### 1️⃣ Clone the repository

```bash
git clone <your-repo-url>
cd Multi_agent(Project)
```

### 2️⃣ Create virtual environment

```bash
python -m venv venv
```

Activate:

```bash
# Windows
venv\Scripts\activate

# Linux/Mac
source venv/bin/activate
```

### 3️⃣ Install dependencies

```bash
pip install -r requirements.txt
```

---

## 🗄️ Database Setup (MySQL)

Make sure MySQL is running.

Update credentials in `db.py`:

```python
host="localhost"
user="root"
password="root"
database="ai_project"
```

Then initialize DB:

```bash
python
>>> from db import init_db
>>> init_db()
```

---

## 🧠 LLaMA Setup (Port 8080)

Start your LLaMA server:

python server.py --port 8080

API Endpoint used:

http://127.0.0.1:8080/completion

## 💎 Gemma Setup (Port 8007)

Gemma is used for chart-related intelligence.

▶️ Start Gemma Server
python gemma_server.py --port 8007

OR (if using llama.cpp / gguf model):

./server -m gemma.gguf --port 8007

📡 Gemma API Endpoint

http://127.0.0.1:8007/completion

---

## ▶️ Run the Application

```bash
uvicorn ai_engine.main:app --reload --port 9000
```

Open in browser:

```
http://127.0.0.1:9000
```

---

## 💬 Usage

### Text Query

```
User: What is FastAPI?
```

→ Response generated using LLaMA

---

### Chart Query

```
User: show chart
User: show line chart
```
→ handled by Gemma + DB
→ Displays chart using database data:

* X-axis → Chat ID / Time
* Y-axis → Response Tokens

---

## 📊 Chart Data Source

Charts are generated from:

**Table: `chat_history`**

* `id`
* `user_message`
* `response_tokens`
* `created_at`

---

## 🔄 Request Flow

```
User Input
   ↓
FastAPI (/ask)
   ↓
Orchestrator
   ↓
 ├── Gemma Agent → DB → Chart Data
 └── LLaMA Agent → LLM API
   ↓
Frontend (Chat UI + Chart.js)
```

## 🔄 Overall Flow

User (Browser UI)
        ↓
Frontend (HTML + JS)
        ↓
POST /ask (FastAPI)
        ↓
Orchestrator (Decision Maker)
   ├── Text → LLaMA Agent (port 8080)
   └── Chart → Gemma Agent + DB (port 8007)
        ↓
Response JSON
        ↓
Frontend renders:
   ├── Text → Chat UI
   └── Chart → Chart.js (Bar / Line)
