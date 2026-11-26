# Project 1: Student Gradebook & Performance Analyzer

## Development Specification --- CLI + PySide6 GUI + SQLite

**Target duration:** 2--3 days\
**Level:** Intermediate Python\
**GUI toolkit:** PySide6\
**Database:** SQLite (`sqlite3`, Python standard library)\
**Deliverables:** CLI application, GUI application, source code, test
evidence, demo video, technical report

------------------------------------------------------------------------

## 1. Project overview

Build a desktop application that stores student details and subject
marks, calculates academic results, and produces class-performance
summaries.

The application must be developed in two interfaces:

1.  **CLI version:** menu-driven text interface.
2.  **GUI version:** desktop interface built with PySide6.

Both interfaces must call the **same business-logic and database
functions**. Do not write one set of calculations for the CLI and a
different set for the GUI.

### Problem statement

Maintaining student marks in separate spreadsheets or notebooks makes it
harder to search records, calculate grades consistently, and review
class performance. This application centralises student records and
calculates results using a consistent grading rule.

### Objectives

-   Store student details and marks for a fixed set of subjects.
-   Add, view, search, update, and delete student records.
-   Calculate total marks, average, percentage, and grade.
-   Identify the highest and lowest performers.
-   Display a class summary.
-   Persist data in SQLite so records remain after the program closes.

### Scope boundary for a 2--3 day assessment

Keep the project deliberately small: - Use one class/group of
students. - Use a fixed subject list configured in the application. -
Use a fixed maximum mark per subject, such as 100. - Use one grading
scale, documented below. - Do not add login, roles, cloud sync,
attendance, PDF export, or complex charts. - Deleting a student should
also delete that student's marks through a foreign-key cascade.

------------------------------------------------------------------------

## 2. Functional requirements

### 2.1 Required features in both CLI and GUI

  -----------------------------------------------------------------------
  ID                      Feature                 Expected behaviour
  ----------------------- ----------------------- -----------------------
  FR-01                   Add student             Save student ID, name,
                                                  and class/section

  FR-02                   Enter marks             Save one mark per
                                                  configured subject

  FR-03                   View students           Show all saved students

  FR-04                   Search student          Search by student ID or
                                                  name

  FR-05                   Update student          Edit name or
                                                  class/section

  FR-06                   Update marks            Change a student's
                                                  subject marks

  FR-07                   Calculate result        Show total, average,
                                                  percentage, and grade

  FR-08                   Class summary           Show student count,
                                                  class average, highest
                                                  and lowest percentage

  FR-09                   Delete student          Delete the student and
                                                  associated marks

  FR-10                   Data persistence        Retain data after
                                                  closing and reopening
                                                  the application
  -----------------------------------------------------------------------

**Parity rule:** Every required operation must be available from both
interfaces. If a feature is intentionally omitted from one interface, it
is not complete.

### 2.2 Suggested CLI menu

``` text
========== STUDENT GRADEBOOK ==========
1. Add student
2. Enter / update subject marks
3. View all students
4. Search student
5. View student result
6. View class performance summary
7. Update student details
8. Delete student
9. Exit
Enter choice:
```

### 2.3 Suggested GUI screens

Use a `QMainWindow` with a simple menu or tabs:

-   **Dashboard:** total students, class average, highest percentage,
    lowest percentage.
-   **Students:** table of students, search box, add/edit/delete
    actions.
-   **Marks:** select a student and enter marks for each subject.
-   **Result:** show subject marks, total, average, percentage, and
    grade.

A `QTableWidget` is adequate for this small project. A `QTableView` with
a custom model is a good extension, but not necessary for the deadline.

------------------------------------------------------------------------

## 3. Business rules and calculations

Write these rules once in the core logic and call them from both
interfaces.

### 3.1 Suggested configuration

``` python
SUBJECTS = ["Python", "Database", "Computer Networks", "Web Technology"]
MAX_MARK_PER_SUBJECT = 100
```

The subject list can be changed before the project begins. Do not let
users add subjects dynamically unless there is enough time to implement
and test that feature.

### 3.2 Validation rules

-   Student ID is required and must be unique.
-   Student name is required and cannot contain only spaces.
-   Class/section is required.
-   A mark must be numeric.
-   Each mark must be between 0 and 100 inclusive.
-   A result should be calculated only when marks exist for all
    configured subjects.
-   Prevent duplicate marks for the same student and subject.
-   Show a clear error message for invalid input; do not crash.

### 3.3 Result calculations

For four subjects:

``` text
total = sum(subject_marks)
average = total / number_of_subjects
percentage = (total / maximum_possible_marks) * 100
```

Because every subject is out of 100, average and percentage have the
same numeric value. Keep both labels if the assessment expects them, but
explain this in the report.

Suggested grade scale (make it visible in the application/report):

    Percentage Grade
  ------------ -------
       90--100 A+
     80--89.99 A
     70--79.99 B
     60--69.99 C
     50--59.99 D
      Below 50 F

Example:

``` python
def calculate_grade(percentage: float) -> str:
    if percentage >= 90:
        return "A+"
    if percentage >= 80:
        return "A"
    if percentage >= 70:
        return "B"
    if percentage >= 60:
        return "C"
    if percentage >= 50:
        return "D"
    return "F"
```

Use `None` or a clear validation result when marks are incomplete. Do
not silently treat missing marks as zero.

------------------------------------------------------------------------

## 4. System design

### 4.1 Architecture

Use a simple three-layer structure:

``` text
                 USER
                  |
          +-------+-------+
          |               |
       CLI UI          PySide6 UI
    (main_cli.py)     (main_gui.py)
          |               |
          +-------+-------+
                  |
           SERVICE / LOGIC
          (services/*.py)
                  |
            REPOSITORY
          (database/*.py)
                  |
             SQLite DB
          (gradebook.db)
```

Responsibilities:

-   **Interface layer:** reads user input, displays data, and shows
    errors.
-   **Service layer:** validates inputs and applies gradebook rules.
-   **Repository/database layer:** runs SQL queries and returns records.
-   **SQLite:** stores students and marks persistently.

Do not place SQL statements or grade calculations directly inside GUI
button callbacks.

### 4.2 Suggested project structure

``` text
student_gradebook/
│
├── main_cli.py
├── main_gui.py
├── requirements.txt
├── README.md
│
├── config.py
│
├── core/
│   ├── __init__.py
│   ├── grade_service.py
│   └── validators.py
│
├── database/
│   ├── __init__.py
│   ├── connection.py
│   ├── schema.py
│   └── student_repository.py
│
└── gui/
    ├── __init__.py
    └── main_window.py
```

Keep the structure this small. Do not create extra modules without a
clear responsibility.

### 4.3 Database design

Use SQLite with two tables.

#### `students`

  Column          Type   Rules
  --------------- ------ -------------
  student_id      TEXT   Primary key
  name            TEXT   Not null
  class_section   TEXT   Not null
  created_at      TEXT   Timestamp

#### `marks`

  Column       Type      Rules
  ------------ --------- -----------------------------
  mark_id      INTEGER   Primary key, auto increment
  student_id   TEXT      Foreign key to students
  subject      TEXT      Not null
  mark         REAL      Between 0 and 100

Add a unique constraint on `(student_id, subject)` so one student cannot
have duplicate entries for the same subject.

Example schema:

``` sql
PRAGMA foreign_keys = ON;

CREATE TABLE IF NOT EXISTS students (
    student_id TEXT PRIMARY KEY,
    name TEXT NOT NULL,
    class_section TEXT NOT NULL,
    created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS marks (
    mark_id INTEGER PRIMARY KEY AUTOINCREMENT,
    student_id TEXT NOT NULL,
    subject TEXT NOT NULL,
    mark REAL NOT NULL CHECK (mark >= 0 AND mark <= 100),
    UNIQUE (student_id, subject),
    FOREIGN KEY (student_id)
        REFERENCES students(student_id)
        ON DELETE CASCADE
);
```

Important: SQLite foreign-key enforcement must be enabled on **each
database connection**:

``` python
connection.execute("PRAGMA foreign_keys = ON")
```

### 4.4 Repository operations

Implement database operations in a repository module:

``` python
add_student(student_data)
get_all_students()
search_students(keyword)
update_student(student_id, student_data)
delete_student(student_id)

save_mark(student_id, subject, mark)
get_marks(student_id)
get_student_with_marks(student_id)
get_class_summary()
```

Use parameterised SQL queries (`?` placeholders). Never build SQL by
concatenating user-entered values.

Use transaction handling where multiple related changes must succeed
together.

### 4.5 Service operations

The service layer should expose interface-friendly functions:

``` python
register_student(student_id, name, class_section)
record_mark(student_id, subject, mark)
get_student_result(student_id)
get_all_student_results()
get_performance_summary()
remove_student(student_id)
```

The service validates data, calls the repository, and returns a result
or raises a meaningful application-level error.

------------------------------------------------------------------------

## 5. Required packages and setup

### Packages

  Package    Purpose                  Installation
  ---------- ------------------------ -------------------------------
  PySide6    Desktop GUI              `pip install PySide6`
  sqlite3    SQLite database access   Included with standard Python
  unittest   Unit testing             Included with standard Python

`sqlite3`, `datetime`, `pathlib`, and `unittest` are part of Python's
standard library. Do not try to install them with pip.

### `requirements.txt`

``` text
PySide6
```

### Environment setup

``` bash
python -m venv .venv
```

Windows:

``` bash
.venv\Scripts\activate
```

macOS/Linux:

``` bash
source .venv/bin/activate
```

Install dependencies:

``` bash
pip install -r requirements.txt
```

Check PySide6:

``` bash
python -c "import PySide6; print(PySide6.__version__)"
```

Run the applications:

``` bash
python main_cli.py
python main_gui.py
```

------------------------------------------------------------------------

## 6. Development sequence

### Day 1 --- Database, core logic, and CLI

1.  Create the project folders and virtual environment.
2.  Create the SQLite connection module.
3.  Create the tables and test database initialisation.
4.  Implement student CRUD operations.
5.  Implement mark insertion and updating.
6.  Implement input validation.
7.  Implement total, average, percentage, and grade calculations.
8.  Implement class summary and ranking.
9.  Build the CLI menu using the service functions.
10. Test invalid marks, duplicate IDs, unknown students, and incomplete
    marks.

**Day 1 completion condition:** The complete application must work from
the CLI and retain data after restart.

### Day 2 --- PySide6 GUI

1.  Create the main window.
2.  Add dashboard summary labels.
3.  Add a student table.
4.  Add student registration and edit forms.
5.  Add marks-entry controls.
6.  Add search and delete actions.
7.  Add a result view.
8.  Connect buttons to the same service functions used by the CLI.
9.  Refresh the relevant table or summary after successful changes.
10. Test every feature against the CLI version.

**Day 2 completion condition:** Every required CLI operation must be
available in the GUI.

### Day 3 --- Testing and submission

1.  Test normal and invalid inputs.
2.  Test duplicate student IDs and duplicate subject marks.
3.  Test incomplete marks.
4.  Test delete behaviour and cascading mark deletion.
5.  Close and reopen the application to verify persistence.
6.  Capture CLI and GUI screenshots.
7.  Record a 2--4 minute demonstration.
8.  Complete the technical report.

If only two days are available, reduce GUI styling and documentation
polish; do not remove validation or parity testing.

------------------------------------------------------------------------

## 7. Test plan

  -----------------------------------------------------------------------
  Test ID                 Scenario                Expected result
  ----------------------- ----------------------- -----------------------
  GB-01                   Add a valid student     Student is saved

  GB-02                   Add an existing student Duplicate is rejected
                          ID                      

  GB-03                   Enter mark 75           Mark is saved

  GB-04                   Enter mark -5 or 105    Validation error

  GB-05                   Enter text instead of a Validation error
                          mark                    

  GB-06                   Enter all subject marks Total, average, and
                                                  grade are shown

  GB-07                   Request result with     Incomplete result is
                          missing marks           clearly indicated

  GB-08                   Search by ID or name    Matching students are
                                                  shown

  GB-09                   Delete a student        Student and related
                                                  marks are deleted

  GB-10                   Restart application     Previously saved
                                                  records remain

  GB-11                   View class summary      Correct count and
                                                  performance values

  GB-12                   Repeat tests in GUI     Same outcomes as CLI
  -----------------------------------------------------------------------

Manually compare a few known calculations with a calculator. Test the
same records through both interfaces.

------------------------------------------------------------------------

## 8. Demo video plan

Suggested 2--4 minute sequence:

1.  Introduce the problem and application.
2.  Show the CLI menu.
3.  Add a student and enter subject marks.
4.  Display the calculated result and class summary.
5.  Close the CLI and open the GUI.
6.  Show the same saved student in the GUI.
7.  Search, update, and display the result.
8.  Show that the data remains stored after restarting.

Do not spend most of the video explaining code. Demonstrate working
functionality.

------------------------------------------------------------------------

## 9. Technical report structure

1.  Title page
2.  Abstract
3.  Problem statement
4.  Objectives and scope
5.  Hardware and software requirements
6.  Tools, packages, and technologies
7.  System architecture
8.  Database design and table structure
9.  CLI design and implementation
10. PySide6 GUI design and implementation
11. Business logic and grade calculation
12. Validation and exception handling
13. Testing and test results
14. Screenshots
15. Limitations and future improvements
16. Conclusion
17. References

------------------------------------------------------------------------

## 10. Completion checklist

-   [ ] CLI starts and displays its menu.
-   [ ] GUI starts and displays its main window.
-   [ ] Both interfaces use the same service functions.
-   [ ] SQLite database initialises automatically.
-   [ ] Student CRUD operations work.
-   [ ] Subject marks can be added and updated.
-   [ ] Calculations and grade boundaries are correct.
-   [ ] Invalid inputs are handled.
-   [ ] Incomplete marks are not mistaken for zero.
-   [ ] Data persists after restart.
-   [ ] CLI and GUI feature parity is verified.
-   [ ] Demo video and technical report are ready.

**Definition of done:** A user can complete every required gradebook
operation in either interface, and both interfaces show consistent
results from the same SQLite database.
