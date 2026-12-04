import csv
from datetime import date, datetime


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
