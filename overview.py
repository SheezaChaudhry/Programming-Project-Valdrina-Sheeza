def is_in_next_7_days(today, due_date):
    """Return True if due_date is today or one of the next 6 days."""
    days_left = (due_date - today).days
    return 0 <= days_left <= 6
