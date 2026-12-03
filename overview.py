from datetime import date


def is_in_next_7_days(today, due_date):
    """Return True if due_date is today or one of the next 6 days."""
    days_left = (due_date - today).days
    return 0 <= days_left <= 6


def is_upcoming(today, item):
    """Return True if the item is open and due in the next 7 days."""
    if item["status"] != "open":
        return False
    due_date = date.fromisoformat(item["due_date"])
    return is_in_next_7_days(today, due_date)


def upcoming_sort_key(entry):
    """Sort key: date first, then deadlines before milestones, id, step."""
    kind, item = entry
    if kind == "deadline":
        return (item["due_date"], 0, int(item["id"]), 0)
    return (item["due_date"], 1, int(item["deadline_id"]),
            int(item["step"]))
    
