MOCK_BUSY = [
    {"start": "2026-04-02T09:00:00", "end": "2026-04-02T10:00:00", "title": "Team standup"},
    {"start": "2026-04-02T11:00:00", "end": "2026-04-02T12:00:00", "title": "Design review"},
    {"start": "2026-04-02T13:00:00", "end": "2026-04-02T14:00:00", "title": "1:1 sync"},
    {"start": "2026-04-03T10:00:00", "end": "2026-04-03T11:30:00", "title": "Workshop"},
    {"start": "2026-04-03T15:00:00", "end": "2026-04-03T16:00:00", "title": "Stakeholder review"}
]

SUGGESTED_FREE_SLOTS = [
    {"start": "2026-04-02T10:00:00", "end": "2026-04-02T11:00:00"},
    {"start": "2026-04-02T14:30:00", "end": "2026-04-02T16:00:00"},
    {"start": "2026-04-03T11:30:00", "end": "2026-04-03T13:00:00"},
    {"start": "2026-04-04T09:30:00", "end": "2026-04-04T11:00:00"}
]

def list_upcoming_events():
    return MOCK_BUSY

def get_free_busy():
    return {
        "busy": MOCK_BUSY,
        "suggested_free_slots": SUGGESTED_FREE_SLOTS
    }

def create_time_block(title: str, start: str, end: str):
    event = {
        "id": f"event-{title.lower().replace(' ', '-')}",
        "title": title,
        "start": start,
        "end": end
    }
    return event