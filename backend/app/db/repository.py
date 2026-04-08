import uuid
from datetime import datetime
from app.db.firestore_client import db

def save_note(user_id: str, title: str, raw_text: str):
    note_id = str(uuid.uuid4())
    payload = {
        "id": note_id,
        "user_id": user_id,
        "title": title,
        "raw_text": raw_text,
        "created_at": datetime.utcnow().isoformat()
    }
    db.collection("notes").document(note_id).set(payload)
    return payload

def save_commitment(data: dict):
    commitment_id = str(uuid.uuid4())
    payload = {
        "id": commitment_id,
        "note_id": data.get("note_id"),
        "user_id": data.get("user_id"),
        "title": data.get("title"),
        "description": data.get("description"),
        "source_type": data.get("source_type", "note"),
        "source_ref": data.get("source_ref"),
        "owner_name": data.get("owner_name"),
        "deadline": data.get("deadline"),
        "status": data.get("status", "open"),
        "scheduled": data.get("scheduled", False),
        "task_ref": data.get("task_ref"),
        "calendar_ref": data.get("calendar_ref"),
        "suggested_slot": data.get("suggested_slot"),
        "priority": data.get("priority", "medium"),
        "risk_score": data.get("risk_score", 0),
        "risk_label": data.get("risk_label", "low"),
        "confidence": data.get("confidence", 0.0),
        "evidence_snippet": data.get("evidence_snippet"),
        "created_at": datetime.utcnow().isoformat(),
        "updated_at": datetime.utcnow().isoformat(),
    }
    db.collection("commitments").document(commitment_id).set(payload)
    return payload

def list_commitments():
    docs = db.collection("commitments").stream()
    return [doc.to_dict() for doc in docs]

def list_open_commitments():
    docs = db.collection("commitments").where("status", "==", "open").stream()
    return [doc.to_dict() for doc in docs]

def update_commitment(commitment_id: str, updates: dict):
    updates["updated_at"] = datetime.utcnow().isoformat()
    db.collection("commitments").document(commitment_id).update(updates)

def list_high_risk_commitments():
    docs = db.collection("commitments").where("risk_label", "==", "high").stream()
    return [doc.to_dict() for doc in docs]

def list_unscheduled_commitments():
    docs = db.collection("commitments").where("scheduled", "==", False).stream()
    return [doc.to_dict() for doc in docs]

def list_commitments_by_user(user_id: str):
    docs = db.collection("commitments").where("user_id", "==", user_id).stream()
    return [doc.to_dict() for doc in docs]

def reset_user_data(user_id: str):
    for collection_name in ["notes", "commitments"]:
        docs = db.collection(collection_name).where("user_id", "==", user_id).stream()
        for doc in docs:
            doc.reference.delete()