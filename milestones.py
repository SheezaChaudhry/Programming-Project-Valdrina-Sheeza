from datetime import timedelta
def generate_milestone_dates(today, deadline_date, count):
    """Return `count` due dates, evenly spaced from today to the deadline."""
    days_left = (deadline_date - today).days
    due_dates = []
    for step in range(1, count + 1):
        offset = (step * days_left) // count
        due_date = today + timedelta(days=offset)
        due_dates.append(due_date)
    return due_dates
