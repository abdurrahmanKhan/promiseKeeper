from app.mcp.mock_calendar_server import get_free_busy

class CalendarSchedulingAgent:
    def run(self, commitments: list[dict]):
        free_busy = get_free_busy()
        slots = free_busy["suggested_free_slots"]

        sorted_commitments = sorted(
            commitments,
            key=lambda c: (c.get("deadline") is None, c.get("deadline") or "")
        )

        for i, commitment in enumerate(sorted_commitments):
            if i < len(slots):
                commitment["scheduled"] = True
                commitment["calendar_ref"] = f"slot-{i+1}"
                commitment["suggested_slot"] = slots[i]
            else:
                commitment["scheduled"] = False
                commitment["calendar_ref"] = None
                commitment["suggested_slot"] = None

        return sorted_commitments