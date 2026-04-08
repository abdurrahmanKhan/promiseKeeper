# 📌 PromiseKeeper

*PromiseKeeper* is a multi-agent AI “Chief of Staff” that captures commitments from unstructured inputs (notes), reconciles them with tasks and schedules, identifies execution risks, and generates a realistic weekly plan.

---

## 🚨 Problem

In real-world workflows, commitments are scattered across:
- notes  
- conversations  
- tasks  
- calendars  

Traditional tools:
- require manual task entry  
- do not capture implicit commitments  
- do not predict execution risk  

👉 Result: missed deadlines, forgotten work, and lack of execution visibility.

---

## 💡 Solution

PromiseKeeper transforms *unstructured intent → structured execution* by:

- extracting commitments from notes  
- reconciling them with tasks  
- checking scheduling feasibility  
- identifying missing tasks  
- evaluating execution risk  
- generating a weekly execution plan  

---

## ⭐ Why It’s Different

> *Most tools track tasks. PromiseKeeper tracks promises.*

Unlike traditional systems, PromiseKeeper:
- automatically extracts commitments from natural language  
- detects missing tasks and unscheduled work  
- predicts which commitments are likely to fail  
- provides actionable execution planning  

---

## 🧠 Architecture

PromiseKeeper is built using a *multi-agent architecture*:

### 🔹 Primary Agent
- *ChiefOfStaffAgent* — orchestrates the entire workflow  

### 🔹 Sub-agents
- *CommitmentExtractionAgent* → extracts commitments from notes  
- *TaskReconciliationAgent* → maps commitments to tasks  
- *CalendarSchedulingAgent* → checks scheduling feasibility  
- *RiskAnalysisAgent* → evaluates execution risk  
- *Planner Agent* → generates weekly plan  
- *LedgerAgent* → stores structured commitment data  

### 🔹 Shared State
- *Firestore (Promise Ledger)* → stores commitments and enables coordination  

---

## 🔄 Workflow
User Notes-> Commitment Extraction -> Task Reconciliation -> Calendar Scheduling Check -> Risk-> Firestore (Promise Ledger)->Planner Agent->Weekly Plan + Tradeoffs

## ⚙️ Tech Stack

- *FastAPI* → backend API  
- *Streamlit* → interactive UI  
- *Firestore* → structured data storage  
- *Google Cloud Run* → deployment  
- *Python* → implementation  

---

## 📂 Project Structure
promisekeeper/  
├──backend/ # FastAPI backend (agents + APIs)   
├── streamlit_app/ # Streamlit frontend    
└── README.md

---

## 🚀 Local Setup

### 1️⃣ Backend

```bash
cd backend
pip install -r requirements.txt
uvicorn app.main:app --reload --host 0.0.0.0 --port 8080
```

### 2️⃣ Frontend
```bash
cd streamlit_app
pip install -r requirements.txt
streamlit run app.py --server.port 8501 --server.address 0.0.0.0
```
🧪 Demo Flow  
Reset Demo  
Ingest Notes  
View Overview  
View Risk Report  
Generate Weekly Plan

---
### Example Input
```bash
I will send the revised architecture deck by Thursday.
Follow up with Priya next week on integration blockers.
Block 2 hours for hackathon demo prep.
Share the risk update with the team before Friday.
Prepare questions for the mentor review on Monday.
I should clean up the API docs soon.
Need to confirm judging criteria with the program team.
Schedule 30 minutes to rehearse the demo.
```
---

### 📊 Key Features  
Extract commitments from notes  
Detect missing tasks  
Identify unscheduled commitments  
Risk scoring (low / medium / high)  
Weekly execution planning  
Tradeoff recommendations  
Structured promise tracking  

### ☁️ Deployment  
Backend deployed on Cloud Run  
Streamlit UI deployed on Cloud Run  
