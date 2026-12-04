from datetime import date

from milestones import format_date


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


def collect_upcoming(today, deadlines, milestones):
    """Return the open items due in the next 7 days as (kind, item) pairs."""
    entries = []
    for deadline in deadlines:
        if is_upcoming(today, deadline):
            entries.append(("deadline", deadline))
    for milestone in milestones:
        if is_upcoming(today, milestone):
            entries.append(("milestone", milestone))
    return sorted(entries, key=upcoming_sort_key)


def find_deadline(deadlines, deadline_id):
    """Return the deadline with this id, or None if there is none."""
    for deadline in deadlines:
        if deadline["id"] == deadline_id:
            return deadline
    return None


def format_upcoming_row(kind, item, deadline):
    """Return one overview row as text."""
    text = (f"{format_date(item['due_date'])} | {kind.capitalize()} "
            f"| {deadline['subject']} | {deadline['title']}")
    if kind == "milestone":
        text = text + f" | Step {item['step']}"
    return text


def show_upcoming(today, deadlines, milestones):
    """Print the overview of everything due in the next 7 days."""
    entries = collect_upcoming(today, deadlines, milestones)
    if len(entries) == 0:
        print("No upcoming deadlines in the next 7 days")
        return
    for kind, item in entries:
        if kind == "deadline":
            deadline = item
        else:
            deadline = find_deadline(deadlines, item["deadline_id"])
        if deadline is not None:
            print(format_upcoming_row(kind, item, deadline))
