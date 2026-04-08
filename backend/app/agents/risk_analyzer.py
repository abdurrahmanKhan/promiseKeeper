from app.services.scoring import compute_risk

class RiskAnalysisAgent:
    def run(self, commitments: list[dict]):
        for commitment in commitments:
            score, label, explanation = compute_risk(commitment)
            commitment["risk_score"] = score
            commitment["risk_label"] = label
            commitment["risk_explanation"] = explanation
        return commitments