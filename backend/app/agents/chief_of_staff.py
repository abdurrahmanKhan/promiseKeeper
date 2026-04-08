from app.agents.commitment_extractor import CommitmentExtractionAgent
from app.agents.task_reconciler import TaskReconciliationAgent
from app.agents.scheduler import CalendarSchedulingAgent
from app.agents.risk_analyzer import RiskAnalysisAgent
from app.agents.ledger_agent import LedgerAgent

class ChiefOfStaffAgent:
    def __init__(self):
        self.extractor = CommitmentExtractionAgent()
        self.reconciler = TaskReconciliationAgent()
        self.scheduler = CalendarSchedulingAgent()
        self.risk = RiskAnalysisAgent()
        self.ledger = LedgerAgent()

    def ingest_notes(self, user_id: str, title: str, text: str):
        note = self.ledger.save_note(user_id, title, text)
        commitments = self.extractor.run(text)
        reconciled = self.reconciler.run(commitments)
        scheduled = self.scheduler.run(reconciled["commitments"])
        analyzed = self.risk.run(scheduled)
        saved = self.ledger.save_commitments(analyzed, note["id"], user_id)

        return {
            "note": note,
            "commitments": saved,
            "missing_tasks": reconciled["missing_tasks"]
        }

    def dashboard(self, user_id: str):
        return self.ledger.list_for_user()