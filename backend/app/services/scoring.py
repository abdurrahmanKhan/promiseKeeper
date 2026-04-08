from datetime import datetime

def compute_risk(commitment: dict) -> tuple[int, str, str]:
    score = 0
    reasons = []

    deadline = commitment.get("deadline")
    if deadline:
        try:
            dt = datetime.fromisoformat(deadline)
            days_left = (dt - datetime.utcnow()).days

            if days_left <= 1:
                score += 50
                reasons.append("deadline is extremely close")
            elif days_left <= 3:
                score += 35
                reasons.append("deadline is near")
            elif days_left <= 5:
                score += 20
                reasons.append("deadline is approaching")
        except Exception:
            pass

    if not commitment.get("task_ref"):
        score += 25
        reasons.append("no linked task")

    if not commitment.get("scheduled"):
        score += 25
        reasons.append("not scheduled")

    if commitment.get("confidence", 1) < 0.65:
        score += 15
        reasons.append("low extraction confidence")

    if commitment.get("scheduled") is False and deadline:
        score += 20
        reasons.append("execution path is incomplete")

    if score >= 50:
        label = "high"
    elif score >= 30:
        label = "medium"
    else:
        label = "low"

    explanation = "Risk is {} because {}.".format(
        label, ", ".join(reasons) if reasons else "no major blockers were detected"
    )
    return score, label, explanation