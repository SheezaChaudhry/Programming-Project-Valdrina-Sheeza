# 📅 Deadline & Study Planner (Console)

A console application in Python for students. It keeps all deadlines in one place, splits big projects into milestones and shows what is due in the next 7 days.

Course: Programming Foundations (AS26/26HS), FHNW  
Team: Sheeza Chaudhry and Valdrina Ramadani Rahimi

## 📝 Analysis

**Problem**

Students have many assignments, projects and exams at the same time. When the deadlines are spread over notes, e-mails and memory, students forget them or notice them too late. Big projects are often started shortly before the deadline, because nobody plans the steps in between.

**Scenario**

A student opens the application at the start of a study session. The app first shows everything that is due in the next 7 days. The student adds new deadlines, looks at all deadlines sorted by date, splits a big project into milestones with their own due dates and marks finished deadlines and milestones as completed. The data is saved in text files, so it is still there the next time the app is started.

### 👤 User Roles

| Role | Description |
|------|-------------|
| **Student** | Keeps track of deadlines, plans big projects in smaller steps and wants to see what is due soon. |

### 📖 User Stories

Six stories, three per team member. Dates are typed and shown as `DD.MM.YYYY`.

| Story | Title | Owner |
|-------|-------|-------|
| US-01 | Add a deadline | Valdrina |
| US-02 | View deadlines sorted by date | Valdrina |
| US-03 | Save and load deadlines | Valdrina |
| US-04 | Split a project into milestones | Sheeza |
| US-05 | Mark a deadline or milestone as completed | Sheeza |
| US-06 | View deadlines for the next 7 days | Sheeza |

---

#### US-01: Add a deadline

**As a** student, **I want** to add a deadline with a subject, title, and due date, **so that** all my deadlines are in one place.

**Acceptance criteria**
- The app asks for subject, title and due date one after the other with the prompts `Subject: `, `Title: ` and `Due date (DD.MM.YYYY): `.
- Subject and title must not be empty or contain only spaces. Leading and trailing spaces are removed before saving.
- Subject and title may contain commas and quotation marks.
- The due date must be a real date in the format `DD.MM.YYYY` (e.g. `15.10.2026`). Past dates are allowed.
- If subject or title is empty, the app shows `Subject must not be empty.` or `Title must not be empty.` and asks again for that field only.
- If the date is empty, in the wrong format, or does not exist (e.g. `31.02.2026`), the app shows `Invalid date. Please use DD.MM.YYYY.` and asks again for the date only.
- *Given* the student enters a valid subject, title, and date, *when* the deadline is submitted, *then* it is added to the list with the next free id and status `open`, it is saved (US-03), and the app shows `Deadline added.`
- *Given* `deadlines.txt` does not exist and the student enters `Programming`, `Project submission` and `06.12.2026`, *then* `deadlines.txt` contains the row `1,Programming,Project submission,2026-12-06,open`.

---

#### US-02: View deadlines sorted by date

**As a** student, **I want** to see all my deadlines sorted by due date, **so that** I know which deadlines come first.

**Acceptance criteria**
- All deadlines are listed from the earliest to the latest due date. Deadlines with the same date are ordered by id.
- Each deadline row shows a running number, subject, title, due date (`DD.MM.YYYY`) and its status.
- An open deadline due before today shows `OVERDUE`. An open deadline due today shows `Due today` and is not marked overdue. Any other open deadline shows the number of days left. A completed deadline shows `Completed` and is never marked overdue.
- The milestones of a deadline appear directly below it, indented, in step order. Each shows a running number, the step, its due date and its status. A progress line such as `1 of 2 milestones completed` follows them.
- Every row, deadline or milestone, gets a running number starting at 1 in display order. Progress lines have no number. US-05 uses the same list.
- If there are no deadlines, the app shows `No deadlines yet.`
- *Given* today is 27.11.2026, *then* the list looks like this:

```
1. English | Essay | 20.11.2026 | OVERDUE | Open
2. Programming | Project submission | 06.12.2026 | 9 days left | Open
3.    Step 1 | 01.12.2026 | Completed
4.    Step 2 | 06.12.2026 | Open
      1 of 2 milestones completed
```

---

#### US-03: Save and load deadlines

**As a** student, **I want** my deadlines to be saved to a file and loaded when I start the application, **so that** I do not have to enter them again.

**Acceptance criteria**
- The application saves deadlines in a file named `deadlines.txt` in the format described in the section "File Processing", including the header row.
- Every change (add or complete) rewrites the file with all deadlines. Saving a new deadline does not delete previously saved deadlines.
- When the application starts, it loads the deadlines from `deadlines.txt` if the file exists.
- *Given* a deadline has been saved, *when* the application is closed and reopened, *then* the deadline is still available with the same id, subject, title, due date and status.
- *Given* `deadlines.txt` does not exist yet, *then* the app starts with an empty list instead of crashing.
- *Given* a line of `deadlines.txt` cannot be read, *then* the app skips it and shows `Warning: skipped an invalid line in deadlines.txt.`
- A subject or title with a comma is still the same after saving and loading.

---

#### US-04: Split a project into milestones

**As a** student, **I want** to split a project into smaller steps with their own due dates, **so that** I can work on it steadily instead of completing everything at the last minute.

**Acceptance criteria**
- The app shows a numbered list of the deadlines (deadlines only, sorted as in US-02) and the student enters the number of one deadline. A number outside the list, empty input or text gives `Invalid number, please try again.` and the app asks again.
- The student then enters the number of milestones. It must be a whole number greater than zero.
- *Given* the student enters `0`, `-2`, `1.5`, or non-numeric text, *then* the app shows `Please enter a whole number greater than zero.` and asks again for the number only.
- *Given* the selected deadline is today or in the past, *then* no milestones are created and the app shows `The deadline must be in the future.`
- *Given* the selected deadline already has milestones, *then* none are created and the app shows `This deadline already has milestones.`
- The number of milestones must not exceed the days left. Otherwise none are created and the app shows `Too many milestones. This deadline allows at most {n}.`
- The due dates are evenly spaced between today and the deadline. Milestone k of n is due today + (k × days left) // n days, rounded down. The last milestone falls on the deadline.
- Each milestone has the id of its deadline, a step number from 1 to n, a due date and the status `open`.
- *Given* today is 15.10.2026, the deadline is 25.10.2026 and the student requests 5 milestones, *then* they are due on 17.10.2026, 19.10.2026, 21.10.2026, 23.10.2026 and 25.10.2026.
- *Given* the same dates and 3 milestones, *then* they are due on 18.10.2026, 21.10.2026 and 25.10.2026.
- *Given* the deadline is in 4 days and the student requests 5 milestones, *then* the app shows `Too many milestones. This deadline allows at most 4.`
- After creating the milestones the app shows `Milestones created.` and saves them to `milestones.txt`. They are loaded again when the application starts.
- *Given* `milestones.txt` does not exist, *then* the app starts without milestones. *Given* a line cannot be read, *then* the app skips it and shows `Warning: skipped an invalid line in milestones.txt.`

---

#### US-05: Mark a deadline or milestone as completed

**As a** student, **I want** to mark a deadline or milestone as completed, **so that** I can track my progress.

**Acceptance criteria**
- The app shows the same numbered list as US-02, with deadlines and milestones, and asks for the number of the item. The student selects a deadline or milestone by its displayed number.
- *Given* the student enters a valid number, *then* the status of that item changes to `completed` (shown as `Completed`) and the app shows `Marked as completed.`
- *Given* the item is already completed, *then* nothing changes and the app shows `This item is already completed.`
- Marking a deadline does not change its milestones, and completing all milestones does not complete the deadline.
- *Given* the list shows 5 items, *when* the student enters `7`, empty input, or non-numeric text such as `abc`, *then* the app displays `Invalid number, please try again.` and asks again.
- *Given* a project contains 5 milestones and 2 are completed, *when* progress is displayed, *then* the app shows `2 of 5 milestones completed`. After a milestone is marked, the progress line of its deadline is shown.
- The change is saved to `deadlines.txt` or `milestones.txt` immediately, so a completed item remains marked as completed after the application is restarted.
- *Given* there are no deadlines, *then* the app shows `No deadlines yet.` and returns to the menu.

---

#### US-06: View deadlines for the next 7 days

**As a** student, **I want** to see what is due in the next 7 days when I open the application, **so that** I do not miss upcoming deadlines.

**Acceptance criteria**
- When the application starts, after loading the files and before the main menu, it displays all open deadlines and milestones due within the next 7 days. The same overview is a menu entry.
- Only incomplete items are displayed.
- Items are sorted by due date in ascending order. On the same date, deadlines come before milestones, then by id and step.
- The 7-day period includes today and the following 6 calendar days. Overdue items are not part of it.
- Each row shows the due date, `Deadline` or `Milestone`, subject and title, and for a milestone its step, e.g. `05.12.2026 | Deadline | Maths | Exam`.
- *Given* an incomplete milestone is due in 3 days, *when* the application starts, *then* the milestone appears in the list.
- *Given* an item is already completed, *when* the application starts, *then* the item does not appear in the list.
- *Given* an item is due in 6 days, *then* it appears. *Given* an item is due in 7 or 8 days, *then* it does not appear in the 7-day overview.
- *Given* no open items are due within the next 7 days, *then* the application displays `No upcoming deadlines in the next 7 days`.

---

**Use cases:**
- Add Deadline
- View Deadlines (sorted by date, with milestones)
- Split a Deadline into Milestones
- Mark a Deadline or Milestone as Completed
- View the Next 7 Days

**Out of scope in this version:** editing or deleting a deadline, changing the date of a single milestone, and setting a completed item back to open.

---

## ✅ Project Requirements

The application meets the three criteria of the project guidelines.

---

### 1. Interactive App (Console Input)

The application interacts with the user via the console. When it starts, it loads the data files, shows the overview of the next 7 days and then the main menu. After every action the menu is shown again.

```
1. Add a deadline
2. View all deadlines
3. Split a deadline into milestones
4. Mark a deadline or milestone as completed
5. Show the next 7 days
0. Quit
Choose an option:
```

The student chooses an option by entering its number. Users can:
- Add a deadline (subject, title, due date)
- View all deadlines and milestones in a numbered list
- Split a deadline into milestones by entering the number of the deadline and the number of milestones
- Mark a deadline or milestone as completed by entering its number
- See what is due in the next 7 days
- Quit with `0`. Every change is saved when it is made, so no data is lost.

---

### 2. Data Validation

The application validates all user input, so that a typing mistake does not crash the program or create wrong data. The program asks again until the input is valid.

- **Number of milestones (US-04):** The input must be a whole number greater than zero. Spaces around the number are ignored. `0`, `-2`, `1.5` and text are rejected (`parse_milestone_count` in `milestones.py`):
  ```python
  def parse_milestone_count(text):
      """Return the number as int, or None if not a whole number > 0."""
      text = text.strip()
      if not text.isdecimal():
          return None
      count = int(text)
      if count < 1:
          return None
      return count
  ```

- **Number of an item in a list (US-04, US-05):** The number must be between 1 and the length of the list. Otherwise the app shows `Invalid number, please try again.` and asks again (`ask_for_row` in `completion.py`):
  ```python
  def ask_for_row(rows):
      """Ask for a row number until it is valid. Return that row."""
      while True:
          text = input("Number of the item: ")
          number = parse_number_in_list(text, len(rows))
          if number is not None:
              return rows[number - 1]
          print("Invalid number, please try again.")
  ```

- **Rules for splitting a deadline (US-04):** A deadline that is today or in the past, or that already has milestones, cannot be split. The number of milestones must not be larger than the days left (`check_deadline_for_split` and `check_milestone_count` in `milestones.py`):
  ```python
  def check_milestone_count(today, deadline_date, count):
      """Return an error if there are too many milestones, else None."""
      days_left = (deadline_date - today).days
      if count > days_left:
          return ("Too many milestones. "
                  f"This deadline allows at most {days_left}.")
      return None
  ```

- **Lines in the data files (US-03, US-04):** When a file is loaded, every line is checked. A line with a wrong number of fields, a wrong status or a date that does not exist is skipped, and the app shows a warning instead of crashing (`is_valid_milestone` and `load_milestones` in `milestones.py`):
  ```python
  for row in reader:
      if is_valid_milestone(row):
          milestones.append(row)
      else:
          print(f"Warning: skipped an invalid line in {filename}.")
  ```

- **New deadline (US-01):** Subject and title must not be empty, and the due date must be a real date in the format `DD.MM.YYYY`. Only the field with the wrong value is asked again.
  If the date is not real or not in the format `DD.MM.YYYY`,
  the function returns `None` and the app asks again 
  (`parse_due_date` in `deadlines.py`):
  ```python
  def parse_due_date(text):
      """Return the date for text like 06.12.2026, or None if invalid."""
      try:
          return datetime.strptime(text.strip(), "%d.%m.%Y").date()
      except ValueError:
          return None
  ```
  
- **Main menu:** Any entry that is not in the menu gives `Invalid choice, please try again.` and the menu is shown again.

---

### 3. File Processing

The application reads and writes data using two text files in CSV format. They are read and written with Python's `csv` module, so commas and quotation marks in a title cannot break the format. Both files have a header row.

- **`deadlines.txt`:** one line per deadline (id, subject, title, due date, status).
  ```
  id,subject,title,due_date,status
  1,Programming,Project submission,2026-12-06,open
  ```

- **`milestones.txt`:** one line per milestone. `deadline_id` is the id of the deadline it belongs to, `step` counts from 1.
  ```
  deadline_id,step,due_date,status
  1,1,2026-12-01,completed
  1,2,2026-12-06,open
  ```

Rules for both files:
- Dates are stored as `YYYY-MM-DD` and shown to the student as `DD.MM.YYYY`.
- The status is either `open` or `completed`.
- Every change rewrites the whole file from the lists in memory, so earlier entries are never lost.
- A missing file means an empty list. The file is created on the first save.
- The number the student types is never stored. It is only the position of a row in the list that was shown.

Example of writing and reading (`milestones.py`):
```python
def save_milestones(filename, milestones):
    """Write all milestones to the file, including the header line."""
    with open(filename, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=FIELDNAMES)
        writer.writeheader()
        writer.writerows(milestones)
```

## ⚙️ Implementation

### Technology
- Python 3.x
- Environment: Visual Studio Code and GitHub
- No external libraries

### 📂 Repository Structure
```text
Programming-Project-Valdrina-Sheeza/
├── main.py              # program start and main menu
├── deadlines.py         # US-01 to US-03: add, show, save and load deadlines
├── milestones.py        # US-04 and shared helper functions
├── completion.py        # US-05: mark as completed and progress
├── overview.py          # US-06: overview of the next 7 days
├── test_milestones.py   # tests for milestones.py
├── test_completion.py   # tests for completion.py
├── test_overview.py     # tests for overview.py
├── test_deadlines.py    # tests for deadlines.py 
├── deadlines.txt        # data file (created by the app)
├── milestones.txt       # data file (created by the app)
└── README.md            # project description
```

### How to Run
1. Open the project folder in a terminal.
2. Run:
   ```bash
   python3 main.py
   ```

To run the tests, run each test file. It prints `All tests passed.` if everything is fine:
```bash
python3 test_milestones.py
python3 test_completion.py
python3 test_overview.py
python3 test_deadlines.py
```

### Libraries Used

- `csv`: Used to read and write the data files in CSV format with a header row (`DictReader` and `DictWriter`).
- `datetime`: Used for calculations with dates, such as the days left until a deadline, the due dates of milestones and the 7-day period (`date`, `datetime` and `timedelta`). `datetime.strptime` reads dates typed as `DD.MM.YYYY`.

These libraries are part of the Python standard library, so no external installation is required.

## 👥 Team & Contributions

| Name | Contribution |
|------|--------------|
| Valdrina Ramadani Rahimi | Main menu, add a deadline (US-01), view deadlines sorted by date (US-02), save and load deadlines (US-03), tests for US-01 to US-03 |
| Sheeza Chaudhry | Split a project into milestones (US-04), mark a deadline or milestone as completed (US-05), overview of the next 7 days (US-06), shared function `build_rows`, tests for US-04 to US-06 |

## 🤖 Use of AI Tools

Sheeza Chaudhry and Valdrina Ramadani Rahimi used Claude (Anthropic) as a tutor. Claude explained Python concepts, created practice exercises with gaps and hints, helped to find and fix errors and explained Git and GitHub steps. They tested all of their code and can explain it line by line.

## 📝 License

This project is provided for **educational use only** as part of the Programming Foundations module.
