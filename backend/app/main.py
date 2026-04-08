from fastapi import FastAPI
from app.models import NoteIngestRequest, WeeklyPlanRequest
from app.agents.chief_of_staff import ChiefOfStaffAgent
from fastapi.middleware.cors import CORSMiddleware
from app.db.repository import list_high_risk_commitments, list_unscheduled_commitments, list_commitments_by_user

app = FastAPI(title="PromiseKeeper API")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

chief = ChiefOfStaffAgent()

@app.get("/")
def root():
    return {"message": "PromiseKeeper API is running"}

@app.post("/ingest-notes")
def ingest_notes(payload: NoteIngestRequest):
    return chief.ingest_notes(payload.user_id, payload.title, payload.text)

@app.get("/dashboard")
def dashboard(user_id: str):
    commitments = list_commitments_by_user(user_id)

    open_commitments = [c for c in commitments if c.get("status") == "open"]
    high_risk = [c for c in commitments if c.get("risk_label") == "high"]
    medium_risk = [c for c in commitments if c.get("risk_label") == "medium"]
    unscheduled = [c for c in commitments if not c.get("scheduled")]
    missing_tasks = [c for c in commitments if not c.get("task_ref")]

    return {
        "summary": {
            "total": len(commitments),
            "open_commitments": len(open_commitments),
            "high_risk": len(high_risk),
            "medium_risk": len(medium_risk),
            "unscheduled": len(unscheduled),
            "missing_tasks": len(missing_tasks)
        },
        "high_risk_commitments": high_risk,
        "unscheduled_commitments": unscheduled,
        "missing_task_commitments": missing_tasks,
        "commitments": commitments
    }

@app.post("/plan-week")
def plan_week(payload: WeeklyPlanRequest):
    commitments = list_commitments_by_user(payload.user_id)

    plan = []
    at_risk = []
    unscheduled = []

    for c in commitments:
        if c.get("scheduled"):
            plan.append({
                "title": c.get("title"),
                "risk_label": c.get("risk_label"),
                "risk_score": c.get("risk_score"),
                "deadline": c.get("deadline"),
                "suggested_slot": c.get("suggested_slot")
            })
        else:
            unscheduled.append(c)

        if c.get("risk_label") == "high":
            at_risk.append({
                "title": c.get("title"),
                "risk_score": c.get("risk_score"),
                "reason": c.get("risk_explanation")
            })

    tradeoffs = []
    if at_risk:
        tradeoffs.append("Prioritize high-risk commitments before low-priority admin work.")
    if len(unscheduled) > 0:
        tradeoffs.append("Some commitments remain unscheduled; defer lower-urgency items or add focus blocks.")
    if len(plan) >= 3:
        tradeoffs.append("Your week is getting busy; batch related commitments into fewer work blocks.")

    return {
        "user_id": payload.user_id,
        "plan": plan,
        "at_risk": at_risk,
        "unscheduled": [
            {
                "title": c.get("title"),
                "deadline": c.get("deadline"),
                "risk_label": c.get("risk_label")
            }
            for c in unscheduled
        ],
        "tradeoffs": tradeoffs
    }

@app.get("/risk-report")
def risk_report(user_id: str):
    commitments = list_commitments_by_user(user_id)
    high_risk = [c for c in commitments if c.get("risk_label") == "high"]
    medium_risk = [c for c in commitments if c.get("risk_label") == "medium"]
    unscheduled = [c for c in commitments if not c.get("scheduled")]
    missing_tasks = [c for c in commitments if not c.get("task_ref")]

    return {
        "summary": {
            "high_risk_count": len(high_risk),
            "medium_risk_count": len(medium_risk),
            "unscheduled_count": len(unscheduled),
            "missing_task_count": len(missing_tasks)
        },
        "high_risk": high_risk,
        "medium_risk": medium_risk,
        "unscheduled": unscheduled,
        "missing_tasks": missing_tasks
    }

@app.post("/reset-demo")
def reset_Demo(user_id: str):
    chief.ledger.reset_user_data(user_id)
    return {"message": f"Reset data for {user_id}"}