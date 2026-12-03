from datetime import date

from milestones import load_milestones, split_into_milestones
from overview import show_upcoming

MILESTONES_FILE = "milestones.txt"


def main():
    """Show the main menu of the study planner."""
    # Later: show the 7-day overview (US-06) here, before the menu.
    deadlines = []  # Later: load the deadlines here (US-03)
    milestones = load_milestones(MILESTONES_FILE)
    while True:
        print("1. Add a deadline")
        print("2. View all deadlines")
        print("3. Split a deadline into milestones")
        print("4. Mark a deadline or milestone as completed")
        print("5. Show the next 7 days")
        print("0. Quit")
        choice = input("Choose an option: ")
        if choice == "1":
            print("Add a deadline - coming soon")
        elif choice == "2":
            print("View all deadlines - coming soon")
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
