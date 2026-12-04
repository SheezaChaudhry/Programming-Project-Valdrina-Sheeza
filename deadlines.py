import csv
from datetime import date 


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