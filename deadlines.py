import csv
from datetime import date, datetime

from completion import progress_line
from milestones import format_date


FIELDNAMES = ["id", "subject", "title", "due_date", "status"]


def save_deadlines(filename, deadlines):
     """Write all deadlines to the file, including the header line."""
     with open(filename, "w", newline="", encoding="utf-8") as file:
          writer = csv.DictWriter(file, fieldnames=FIELDNAMES)
          writer.writeheader()
          writer.writerows(deadlines)


def is_valid_deadline(row):
     """Return True if the row has valid values in all five fields."""
     if set(row) != set(FIELDNAMES):
          return False 
     if None in row.values():
          return False 
     if not row["id"].isdecimal():
          return False
     if row["subject"].strip() == "" or row["title"].strip() == "":
          return False
     if row["status"] not in ("open", "completed"):
          return False 
     try:
          date.fromisoformat(row["due_date"])
     except ValueError:
          return False 
     return True


def load_deadlines(filename):
     """Return all deadlines from the file as a list of dicts."""
     deadlines = []
     try:
          with open(filename, newline="", encoding="utf-8") as file:
               reader = csv.DictReader(file)
               for row in reader:
                    if is_valid_deadline(row):
                         deadlines.append(row)
                    else:
                         print(f"Warning: skipped an invalid line in {filename}.")
     except FileNotFoundError:
          return []
     return deadlines 


def parse_due_date(text):
     """Return the date for text like 06.12.2026, or None if it is invalid."""
     try:
          return datetime.strptime(text.strip(), "%d.%m.%Y").date()
     except ValueError:
          return None


def next_id(deadlines):
    """Return the next free id: the highest id + 1, or 1 if there are none.""" 
    highest = 0 
    for deadline in deadlines:
        if int(deadline["id"]) > highest:
            highest = int(deadline["id"])
    return highest + 1


def create_deadline(deadlines, subject, title, due_date):
    """Return a new open deadline as a dict."""
    return {
         "id": str(next_id(deadlines)),
         "subject": subject,
         "title": title,
         "due_date": due_date.isoformat(),
         "status": "open",
    }


def ask_for_text(prompt, field_name):
     """Ask until the user types something that is not empty."""
     while True:
          text = input(prompt).strip()
          if text != "":
               return text 
          print(f"{field_name} must not be empty.")


def ask_for_due_date():
     """Ask until the user types a valid date in the format DD.MM.YYYY."""
     while True:
          due_date = parse_due_date(input("Due date (DD.MM.YYYY): "))
          if due_date is not None:
               return due_date
          print("Invalid date. Please use DD.MM.YYYY.")


def add_deadline(deadlines, filename):
     """Ask for a new deadline, add it to the list and save the file."""
     subject = ask_for_text("Subject: ", "Subject")
     title = ask_for_text("Title: ", "Title")
     due_date = ask_for_due_date()
     deadline = create_deadline(deadlines, subject, title, due_date)
     deadlines.append(deadline)
     save_deadlines(filename, deadlines)
     print("Deadline added.")


def days_left_text(due_date, today):
    """Return OVERDUE, Due today, 1 day left or n days left."""
    days_left = (due_date - today).days
    if days_left < 0:
         return "OVERDUE"
    if days_left == 0:
         return "Due today"
    if days_left == 1:
         return "1 day left"
    return f"{days_left} days left"


def format_deadline_row(number, deadline, today):
    """Return one numbered deadline row as text."""
    start = (f"{number}. {deadline['subject']} | {deadline['title']} | "
            f"{format_date(deadline['due_date'])}")
    if deadline["status"] == "completed":
        return f"{start} | Completed"
    due_date = date.fromisoformat(deadline["due_date"])
    return f"{start} | {days_left_text(due_date, today)} | Open"


def format_milestone_row(number, milestone):
    """Return one numbered, indented milestone row as text."""
    if milestone["status"] == "completed":
        status = "Completed"
    else:
        status = "Open"
    return (f"{number}.    Step {milestone['step']} | "
            f"{format_date(milestone['due_date'])} | {status}")


def rows_to_lines(rows, today):
    """Return the text lines for all rows, with progress lines."""
    milestones = []
    for kind, item in rows:
         if kind == "milestone":
              milestones.append(item)
    lines = []
    for index, (kind, item) in enumerate(rows):
         number = index + 1
         if kind == "deadline":
              lines.append(format_deadline_row(number, item, today))
         else:
              lines.append(format_milestone_row(number, item))
              at_end = index + 1 == len(rows)
              if at_end or rows[index + 1][0] == "deadline":
                   deadline_id = item["deadline_id"]
                   lines.append("      " + progress_line(milestones, deadline_id))
    return lines


def show_rows(rows, today):
    """Print all deadlines and milestones, or a message if there are none."""
    if len(rows) == 0:
         print("No deadlines yet.")
         return
    for line in rows_to_lines(rows, today):
         print(line)
