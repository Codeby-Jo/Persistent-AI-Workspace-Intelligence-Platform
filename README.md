# 🧠 WorkspaceAI  
### Persistent AI Workspace Intelligence Platform

WorkspaceAI is an enterprise-style AI operational intelligence platform that continuously captures organizational activities, meetings, engineering updates, risks, dependencies, HR updates, and workspace intelligence into a centralized AI memory system.

The platform simulates a real-world **Company Brain AI architecture** similar to:
- Notion AI
- Glean AI
- Slack AI
- Atlassian Intelligence
- Linear AI
- Enterprise Operational Copilots

---

# 🚀 Features           

## ✅ Live Workspace Feed
Continuously capture live organizational updates.

Examples:
- Engineering activities
- Meetings
- HR announcements
- Marketing updates
- Deployment events
- Client escalations
- Sprint blockers

---

## ✅ AI Workspace Assistant
Context-aware AI assistant powered by GPT-3.5 Turbo through OpenRouter.

The AI can:
- summarize organization activities
- detect blockers
- analyze risks
- provide operational intelligence
- generate executive summaries
- answer organization-aware questions

---

## ✅ Persistent Organization Memory
All activities are categorized and stored into centralized company memory.

Categories:
- Engineering
- Meetings
- HR
- Marketing
- Bugs
- Announcements
- General Operations

---

## ✅ Dependency Intelligence
Automatically detects:
- blocked teams
- workflow dependencies
- coordination issues
- delivery impact

---

## ✅ AI Risk Detection
Detects:
- production failures
- deployment issues
- client escalations
- deadline risks
- security threats
- urgent operational problems

---

## ✅ Daily Organization Summary
AI-generated operational summaries including:
- engineering updates
- HR announcements
- meeting discussions
- blockers
- risks
- deployment progress

---

## ✅ Enterprise SaaS UI
Modern AI startup-inspired interface using:
- Glassmorphism
- Dark enterprise theme
- Operational dashboard layout
- Live workspace feed
- AI intelligence panels

---

# 🏗️ System Architecture

```text
Frontend UI
    ↓

FastAPI Backend
    ↓

Live Feed Engine
    ↓

Company Memory
    ↓

Project Intelligence
    ↓

Dependency Analysis
    ↓

Risk Detection Engine
    ↓

Daily Summary AI
    ↓

AI Workspace Assistant
```

---

# 🧠 AI Model Used

This project uses:

- GPT-3.5 Turbo
- OpenRouter API

The AI processes:
- organizational context
- workspace activities
- dependency intelligence
- operational risks
- company memory

to generate intelligent operational insights.

---

# 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Backend development |
| FastAPI | API framework |
| HTML | Frontend structure |
| CSS | Enterprise SaaS UI |
| JavaScript | Frontend interaction |
| OpenRouter API | AI Gateway |
| GPT-3.5 Turbo | LLM intelligence |
| Uvicorn | FastAPI server |

---

# 📂 Project Structure

```text
workspace-ai/
│
├── backend/
│   ├── main.py
│   ├── ai_engine.py
│   ├── company_memory.py
│   ├── dependency_engine.py
│   ├── alert_engine.py
│   ├── project_state_engine.py
│   ├── summary_engine.py
│   ├── live_feed.py
│   ├── requirements.txt
│   └── .env
│
├── frontend/
│   ├── index.html
│   ├── style.css
│   └── script.js
│
└── README.md
```

---

# ⚙️ Installation

## 1️⃣ Clone Repository

```bash
git clone https://github.com/your-username/workspace-ai.git
```

---

## 2️⃣ Navigate to Backend

```bash
cd workspace-ai/backend
```

---

## 3️⃣ Create Virtual Environment

```bash
python -m venv venv
```

---

## 4️⃣ Activate Virtual Environment

### Windows

```bash
venv\Scripts\activate
```

### Mac/Linux

```bash
source venv/bin/activate
```

---

## 5️⃣ Install Requirements

```bash
pip install -r requirements.txt
```

---

# 🔑 Environment Variables

Create `.env`

```env
OPENROUTER_API_KEY=your_openrouter_api_key
```

---

# ▶️ Run Backend

```bash
uvicorn main:app --reload --port 8001
```

---

# ▶️ Run Frontend

Open:
```text
frontend/index.html
```

using:
- Live Server (VS Code)
OR
- Browser directly

---

# 🧪 Example Workspace Activities

```text
[Engineering] Frontend blocked waiting for authentication API

[Meeting] Client requested dashboard redesign

[Bug] Production server crashed after deployment

[HR] New leave policy activated

[Marketing] LinkedIn AI campaign launched
```

---

# 🤖 Example AI Questions

```text
What are the biggest operational risks today?

Which teams are blocked?

Generate executive operational summary

Summarize organization activities

What happened in recent meetings?
```

---

# 📈 Future Enhancements

- Authentication system
- Database persistence
- Real-time WebSockets
- Multi-user collaboration
- File uploads
- AI meeting summarization
- Slack/Teams integration
- Vector database memory
- RAG architecture
- LangChain agents

---

# Project Vision

WorkspaceAI aims to simulate a centralized AI-powered organizational intelligence system where all company activities continuously synchronize into persistent AI memory, enabling operational awareness, risk intelligence, dependency tracking, and executive-level AI insights.

---

# Author

Joshuaraja


---
