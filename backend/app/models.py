from pydantic import BaseModel

class NoteIngestRequest(BaseModel):
    user_id: str
    title: str
    text: str

class WeeklyPlanRequest(BaseModel):
    user_id: str