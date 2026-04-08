from app.db.repository import save_note, save_commitment, list_commitments_by_user, reset_user_data

class LedgerAgent:
    def save_note(self, user_id: str, title: str, raw_text: str):
        return save_note(user_id, title, raw_text)

    def save_commitments(self, commitments: list[dict], note_id: str, user_id: str):
        saved = []
        for commitment in commitments:
            commitment["note_id"] = note_id
            commitment["user_id"] = user_id
            saved.append(save_commitment(commitment))
        return saved

    def list_for_user(self, user_id: str):
        return list_commitments_by_user(user_id)

    def reset_user_data(self, user_id: str):
        reset_user_data(user_id)