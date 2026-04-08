MOCK_TASKS = [
    {
        "id": "task-1",
        "title": "Send revised architecture deck",
        "status": "open",
        "due_at": "2026-04-03T17:00:00"
    },
    {
        "id": "task-2",
        "title": "Rehearse hackathon demo",
        "status": "open",
        "due_at": "2026-04-04T18:00:00"
    },
    {
        "id": "task-3",
        "title": "Update old onboarding checklist",
        "status": "open",
        "due_at": "2026-04-10T17:00:00"
    },
    {
        "id": "task-4",
        "title": "Prepare questions for mentor review",
        "status": "open",
        "due_at": "2026-04-01T17:00:00"
    }
]

def list_tasks():
    return MOCK_TASKS

def create_task(title: str, due_at: str | None = None):
    task = {
        "id": f"task-{len(MOCK_TASKS)+1}",
        "title": title,
        "status": "open",
        "due_at": due_at
    }
    MOCK_TASKS.append(task)
    return task

def update_task_status(task_id: str, status: str):
    for task in MOCK_TASKS:
        if task["id"] == task_id:
            task["status"] = status
            return task
    return None