import csv
from datetime import date, timedelta


def generate_milestone_dates(today, deadline_date, count):
    """Return `count` due dates, evenly spaced from today to the deadline."""
    days_left = (deadline_date - today).days
    due_dates = []
    for step in range(1, count + 1):
        offset = (step * days_left) // count
        due_date = today + timedelta(days=offset)
        due_dates.append(due_date)
    return due_dates


def parse_milestone_count(text):
    """Return the number as int, or None if it is not a whole number > 0."""
    text = text.strip()
    if not text.isdecimal():
        return None
    count = int(text)
    if count < 1:
        return None
    return count


def check_milestone_count(today, deadline_date, count):
    """Return an error message if there are too many milestones, else None."""
    days_left = (deadline_date - today).days
    if count > days_left:
        return ("Too many milestones. "
                f"This deadline allows at most {days_left}.")
    return None


def check_deadline_for_split(today, deadline, milestones):
    """Return an error message if the deadline cannot be split, else None."""
    due_date = date.fromisoformat(deadline["due_date"])
    if due_date <= today:
        return "The deadline must be in the future."
    for milestone in milestones:
        if milestone["deadline_id"] == deadline["id"]:
            return "This deadline already has milestones."
    return None


def create_milestones(today, deadline, count):
    """Return a list of milestone dicts for the deadline."""
    deadline_date = date.fromisoformat(deadline["due_date"])
    due_dates = generate_milestone_dates(today, deadline_date, count)
    milestones = []
    for step in range(1, count + 1):
        due_date = due_dates[step - 1]
        milestone = {
            "deadline_id": deadline["id"],
            "step": str(step),
            "due_date": due_date.isoformat(),
            "status": "open",
        }
        milestones.append(milestone)
    return milestones


FIELDNAMES = ["deadline_id", "step", "due_date", "status"]


def save_milestones(filename, milestones):
    """Write all milestones to the file, including the header line."""
    with open(filename, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=FIELDNAMES)
        writer.writeheader()
        writer.writerows(milestones)


def is_valid_milestone(row):
    """Return True if the row has valid values in all four fields."""
    if set(row) != set(FIELDNAMES):
        return False
    if None in row.values():
        return False
    if not row["deadline_id"].isdecimal():
        return False
    if not row["step"].isdecimal():
        return False
    if row["status"] not in ("open", "completed"):
        return False
    try:
        date.fromisoformat(row["due_date"])
    except ValueError:
        return False
    return True


def load_milestones(filename):
    """Return all milestones from the file as a list of dicts."""
    milestones = []
    try:
        with open(filename, newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            for row in reader:
                if is_valid_milestone(row):
                    milestones.append(row)
                else:
                    print(f"Warning: skipped an invalid line in {filename}.")
    except FileNotFoundError:
        return []
    return milestones


def deadline_sort_key(deadline):
    """Return a (due_date, id) pair, so deadlines sort by date, then id."""
    return (deadline["due_date"], int(deadline["id"]))


def sort_deadlines(deadlines):
    """Return the deadlines sorted by due date, then by id."""
    return sorted(deadlines, key=deadline_sort_key)


def format_date(date_text):
    """Turn '2026-12-06' into '06.12.2026'."""
    return date.fromisoformat(date_text).strftime("%d.%m.%Y")


def show_deadline_list(deadlines):
    """Print the deadlines as a numbered list, starting at 1."""
    for number in range(1, len(deadlines) + 1):
        deadline = deadlines[number - 1]
        subject = deadline["subject"]
        title = deadline["title"]
        due_date = format_date(deadline["due_date"])
        print(f"{number}. {subject} | {title} | {due_date}")


def parse_number_in_list(text, length):
    """Return the number as int if it is between 1 and length, else None."""
    number = parse_milestone_count(text)
    if number is None or number > length:
        return None
    return number


def ask_for_deadline(deadlines):
    """Show the sorted deadlines and ask for a number until it is valid."""
    if len(deadlines) == 0:
        print("No deadlines yet.")
        return None
    sorted_deadlines = sort_deadlines(deadlines)
    show_deadline_list(sorted_deadlines)
    while True:
        text = input("Number of the deadline: ")
        number = parse_number_in_list(text, len(sorted_deadlines))
        if number is not None:
            return sorted_deadlines[number - 1]
        print("Invalid number, please try again.")


def ask_for_milestone_count():
    """Ask for the number of milestones until it is a whole number > 0."""
    while True:
        text = input("Number of milestones: ")
        count = parse_milestone_count(text)
        if count is not None:
            return count
        print("Please enter a whole number greater than zero.")


def split_into_milestones(today, deadlines, milestones, filename):
    """Let the student split a deadline into milestones.

    Return the list of all milestones, including the new ones.
    """
    deadline = ask_for_deadline(deadlines)
    if deadline is None:
        return milestones
    error = check_deadline_for_split(today, deadline, milestones)
    if error is not None:
        print(error)
        return milestones
    count = ask_for_milestone_count()
    deadline_date = date.fromisoformat(deadline["due_date"])
    error = check_milestone_count(today, deadline_date, count)
    if error is not None:
        print(error)
        return milestones
    new_milestones = create_milestones(today, deadline, count)
    all_milestones = milestones + new_milestones
    save_milestones(filename, all_milestones)
    print("Milestones created.")
    return all_milestones


def milestone_step(milestone):
    """Return the step of a milestone as a number, for sorting."""
    return int(milestone["step"])


def build_rows(deadlines, milestones):
    """Return all rows in display order as (kind, item) pairs.

    Every deadline is followed by its own milestones in step order.
    """
    rows = []
    for deadline in sort_deadlines(deadlines):
        rows.append(("deadline", deadline))
        own_milestones = []
        for milestone in milestones:
            if milestone["deadline_id"] == deadline["id"]:
                own_milestones.append(milestone)
        for milestone in sorted(own_milestones, key=milestone_step):
            rows.append(("milestone", milestone))
    return rows
    
