from datetime import date

from completion import ask_for_row, mark_as_completed, progress_line
from milestones import (build_rows, load_milestones, save_milestones,
                        split_into_milestones)
from overview import show_upcoming
from deadlines import add_deadline, load_deadlines, save_deadlines, show_rows

MILESTONES_FILE = "milestones.txt"
DEADLINES_FILE = "deadlines.txt"


def complete_item(today, deadlines, milestones, deadlines_file,
                  milestones_file):
    """Let the student mark a deadline or a milestone as completed."""
    if len(deadlines) == 0:
        print("No deadlines yet.")
        return
    rows = build_rows(deadlines, milestones)
    show_rows(rows, today)
    kind, item = ask_for_row(rows)
    print(mark_as_completed(item))
    if kind == "deadline":
        save_deadlines(deadlines_file, deadlines)
    else:
        save_milestones(milestones_file, milestones)
        print(progress_line(milestones, item["deadline_id"]))


def main():
    """Show the main menu of the study planner."""
    deadlines = load_deadlines(DEADLINES_FILE)
    milestones = load_milestones(MILESTONES_FILE)
    show_upcoming(date.today(), deadlines, milestones)
    while True:
        print("1. Add a deadline")
        print("2. View all deadlines")
        print("3. Split a deadline into milestones")
        print("4. Mark a deadline or milestone as completed")
        print("5. Show the next 7 days")
        print("0. Quit")
        choice = input("Choose an option: ")
        if choice == "1":
            add_deadline(deadlines, DEADLINES_FILE)
        elif choice == "2":
            show_rows(build_rows(deadlines, milestones), date.today())
        elif choice == "3":
            milestones = split_into_milestones(
                date.today(), deadlines, milestones, MILESTONES_FILE)
        elif choice == "4":
            complete_item(date.today(), deadlines, milestones,
                          DEADLINES_FILE, MILESTONES_FILE)
        elif choice == "5":
            show_upcoming(date.today(), deadlines, milestones)
        elif choice == "0":
            print("Goodbye.")
            break
        else:
            print("Invalid choice, please try again.")


if __name__ == "__main__":
    main()
