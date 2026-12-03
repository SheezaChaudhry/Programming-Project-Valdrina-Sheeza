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
