from app.mcp.mock_tasks_server import list_tasks

class TaskReconciliationAgent:
    def run(self, commitments: list[dict]):
        tasks = list_tasks()
        missing = []

        for commitment in commitments:
            title_words = commitment["title"].lower().split()

            matched = None
            for task in tasks:
                task_title = task["title"].lower()
                overlap = sum(1 for word in title_words[:5] if word in task_title)
                if overlap >= 2:
                    matched = task
                    break

            if matched:
                commitment["task_ref"] = matched["id"]
            else:
                commitment["task_ref"] = None
                missing.append(commitment["title"])

        return {"commitments": commitments, "missing_tasks": missing}