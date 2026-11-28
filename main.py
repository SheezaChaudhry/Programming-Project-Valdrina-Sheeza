def main():
    """Show the main menu of the study planner."""
    # Later: load the data files (US-03, US-04) and show the
    # 7-day overview (US-06) here, before the menu.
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
            print("Split a deadline into milestones - coming soon")
        elif choice == "4":
            print("Mark as completed - coming soon")
        elif choice == "5":
            print("Show the next 7 days - coming soon")
        elif choice == "0":
            print("Goodbye.")
            break
        else:
            print("Invalid choice, please try again.")


if __name__ == "__main__":
    main()
