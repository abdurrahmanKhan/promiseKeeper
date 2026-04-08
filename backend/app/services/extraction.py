def simple_extract_commitments(note_text: str):
    lines = [line.strip() for line in note_text.splitlines() if line.strip()]
    commitments = []

    for line in lines:
        lowered = line.lower()

        if any(keyword in lowered for keyword in [
            "i will", "need to", "follow up", "block", "share",
            "prepare", "schedule", "send", "confirm", "should"
        ]):
            deadline = None
            confidence = 0.85

            if "monday" in lowered:
                deadline = "2026-04-01T17:00:00"
            elif "thursday" in lowered:
                deadline = "2026-04-03T17:00:00"
            elif "friday" in lowered:
                deadline = "2026-04-04T17:00:00"
            elif "next week" in lowered:
                deadline = "2026-04-08T17:00:00"

            if "should" in lowered:
                confidence = 0.60
            elif "need to" in lowered:
                confidence = 0.75
            elif "schedule" in lowered:
                confidence = 0.80

            commitments.append({
                "title": line,
                "description": line,
                "owner_name": "user",
                "deadline": deadline,
                "confidence": confidence,
                "evidence_snippet": line,
                "source_type": "note"
            })

    return commitments