from datetime import date

from milestones import build_rows, load_milestones, split_into_milestones
from overview import show_upcoming
from deadlines import add_deadline, load_deadlines, show_rows

MILESTONES_FILE = "milestones.txt"
DEADLINES_FILE = "deadlines.txt"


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
            print("Mark as completed - coming soon")
        elif choice == "5":
            show_upcoming(date.today(), deadlines, milestones)
        elif choice == "0":
            print("Goodbye.")
            break
        else:
            print("Invalid choice, please try again.")


if __name__ == "__main__":
    main()
    