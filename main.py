def main():
    """Show the main menu of the study planner."""
    while True:
        print("=== Study Planner ===")
        print("1) Add deadline")
        print("2) Show deadlines")
        print("3) Split into steps")
        print("4) Mark as done")
        print("0) Quit")
        choice = input("Choose an option: ")
        if choice == "1":
            print("Add deadline - coming soon")
        elif choice == "2":
            print("Show deadlines - coming soon")
        elif choice == "3":
            print("Split into steps - coming soon")
        elif choice == "4":
            print("Mark as done - coming soon")
        elif choice == "0":
            print("Goodbye!")
            break
        else:
            print("Invalid number, please try again.")


if __name__ == "__main__":
    main()
