# Project 2: Personal Expense & Budget Tracker

## Development Specification --- CLI + Tkinter GUI + SQLite

**Target duration:** 2--3 days\
**Level:** Intermediate Python\
**GUI toolkit:** Tkinter (Python standard library)\
**Database:** SQLite (`sqlite3`, Python standard library)\
**Deliverables:** CLI application, GUI application, source code, test
evidence, demo video, technical report

------------------------------------------------------------------------

## 1. Project overview

Build a personal finance application that records income and expenses,
organises transactions into categories, tracks a monthly spending
budget, and displays useful summaries.

The application must be developed in two interfaces:

1.  **CLI version:** menu-driven text interface.
2.  **GUI version:** desktop interface built with Tkinter.

Both interfaces must use the **same service/business-logic and database
functions**. Do not duplicate calculations in GUI button callbacks.

### Problem statement

People often record spending in scattered notes or try to remember how
much they have spent. This makes it difficult to understand spending
patterns and stay within a monthly budget. The application stores
transactions and provides consistent totals and summaries.

### Objectives

-   Record income and expense transactions.
-   Categorise transactions.
-   Edit, delete, and search transactions.
-   Calculate income, expenses, and balance.
-   Set a monthly expense budget.
-   Show category-wise and month-wise summaries.
-   Store data in SQLite so it remains available after closing the
    program.

### Scope boundary for a 2--3 day assessment

Keep the first version focused: - One local user; no login. - One
currency selected for the entire application (for example, INR). -
Transactions have a date, type, category, description, and amount. -
Budget is a monthly total expense limit. - Use manual date
selection/input; do not connect to banks. - Do not add bank APIs, cloud
sync, recurring payments, investment tracking, or advanced
forecasting. - Use simple text summaries; charts are optional and should
only be added after all core features work.

------------------------------------------------------------------------

## 2. Functional requirements

### 2.1 Required features in both CLI and GUI

  -----------------------------------------------------------------------
  ID                      Feature                 Expected behaviour
  ----------------------- ----------------------- -----------------------
  EX-01                   Add transaction         Save income or expense
                                                  with date, category,
                                                  description, and amount

  EX-02                   View transactions       Show saved
                                                  transactions, newest
                                                  first

  EX-03                   Search/filter           Filter by month, type,
                                                  or category

  EX-04                   Update transaction      Edit a saved
                                                  transaction

  EX-05                   Delete transaction      Delete a selected
                                                  transaction after
                                                  confirmation

  EX-06                   Financial summary       Calculate total income,
                                                  total expenses, and
                                                  balance

  EX-07                   Category summary        Calculate expense
                                                  totals by category

  EX-08                   Set monthly budget      Save an expense limit
                                                  for a selected month

  EX-09                   Budget status           Show amount spent,
                                                  remaining budget, and
                                                  overspending

  EX-10                   Data persistence        Retain data after
                                                  closing and reopening
                                                  the application
  -----------------------------------------------------------------------

### 2.2 Suggested categories

Expense categories: - Food - Transport - Education - Shopping - Bills -
Health - Entertainment - Other

Income categories: - Salary - Allowance - Freelance - Gift - Other

Use a fixed category list for the assessment. This avoids spending time
building category administration.

### 2.3 Suggested CLI menu

``` text
========== PERSONAL EXPENSE TRACKER ==========
1. Add income
2. Add expense
3. View all transactions
4. Search / filter transactions
5. Update transaction
6. Delete transaction
7. View monthly summary
8. View category-wise expenses
9. Set monthly budget
10. View budget status
11. Exit

Enter choice:
```

### 2.4 Suggested GUI screens

Use a main Tkinter window with a simple sidebar or top navigation:

-   **Dashboard:** total income, total expenses, balance, current-month
    budget status.
-   **Transactions:** transaction table, add/edit/delete controls,
    filters.
-   **Add transaction:** date, type, category, description, and amount
    fields.
-   **Reports:** monthly summary and category-wise expense totals.
-   **Budget:** choose month, set limit, view spent and remaining
    amounts.

Use `ttk.Treeview` for the transaction table and `ttk.Combobox` for
type/category selection.

------------------------------------------------------------------------

## 3. Business rules and calculations

Implement these rules once in the service layer. Both CLI and GUI must
call the same functions.

### 3.1 Transaction rules

-   Transaction type must be `income` or `expense`.
-   Amount must be numeric and greater than zero.
-   Date must be a valid date in `YYYY-MM-DD` format.
-   Category is required and must be from the configured category list.
-   Description is required; keep it reasonably short.
-   Store amounts as integer paise where practical, or use a consistent
    decimal strategy. For this beginner/intermediate project, storing
    whole currency units as `REAL` is simpler, but it can introduce
    floating-point rounding issues.
-   **Recommended:** store money as integer minor units (paise for INR).
    Convert rupees to paise at the input boundary and format paise as
    rupees for display.

### 3.2 Financial calculations

For a selected month:

``` text
total_income = sum(all income transactions)
total_expenses = sum(all expense transactions)
balance = total_income - total_expenses
remaining_budget = monthly_budget - total_expenses
```

Budget status:

``` text
if total_expenses > monthly_budget:
    status = "Over budget"
else:
    status = "Within budget"
```

Category-wise expense total:

``` text
category_total = sum(expense amounts for that category in the selected month)
```

Important: - Do not include income in expense totals. - Do not treat a
missing budget as zero; show "Budget not set". - A negative balance is
valid and should be displayed clearly. - Updating or deleting a
transaction must immediately change the relevant totals.

### 3.3 Example service logic

``` python
def calculate_balance(total_income: int, total_expenses: int) -> int:
    return total_income - total_expenses


def calculate_remaining_budget(budget: int, expenses: int) -> int:
    return budget - expenses
```

In this example, amounts are integer minor units, such as paise.

------------------------------------------------------------------------

## 4. System design

### 4.1 Architecture

Use a simple three-layer structure:

``` text
                 USER
                  |
          +-------+-------+
          |               |
       CLI UI          Tkinter UI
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
          (expense_tracker.db)
```

Responsibilities:

-   **Interface layer:** receives input, displays transactions and
    summaries, and shows errors.
-   **Service layer:** validates transaction data and performs
    calculations.
-   **Repository/database layer:** executes SQL statements and returns
    records.
-   **SQLite:** persists transactions and monthly budgets.

Do not place SQL queries or financial calculations directly inside
Tkinter button callbacks.

### 4.2 Suggested project structure

``` text
expense_tracker/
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
│   ├── expense_service.py
│   └── validators.py
│
├── database/
│   ├── __init__.py
│   ├── connection.py
│   ├── schema.py
│   └── expense_repository.py
│
└── gui/
    ├── __init__.py
    └── main_window.py
```

Keep the structure small. A separate module is useful only when it has a
clear responsibility.

### 4.3 Database design

Use two tables: `transactions` and `monthly_budgets`.

#### `transactions`

  Column             Type      Rules
  ------------------ --------- -----------------------------
  transaction_id     INTEGER   Primary key, auto increment
  transaction_date   TEXT      Not null, `YYYY-MM-DD`
  transaction_type   TEXT      `income` or `expense`
  category           TEXT      Not null
  description        TEXT      Not null
  amount_paise       INTEGER   Positive integer
  created_at         TEXT      Timestamp

#### `monthly_budgets`

  Column         Type      Rules
  -------------- --------- ----------------------------------
  budget_id      INTEGER   Primary key, auto increment
  budget_month   TEXT      Unique month in `YYYY-MM` format
  limit_paise    INTEGER   Positive integer

Example schema:

``` sql
CREATE TABLE IF NOT EXISTS transactions (
    transaction_id INTEGER PRIMARY KEY AUTOINCREMENT,
    transaction_date TEXT NOT NULL,
    transaction_type TEXT NOT NULL
        CHECK (transaction_type IN ('income', 'expense')),
    category TEXT NOT NULL,
    description TEXT NOT NULL,
    amount_paise INTEGER NOT NULL CHECK (amount_paise > 0),
    created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS monthly_budgets (
    budget_id INTEGER PRIMARY KEY AUTOINCREMENT,
    budget_month TEXT NOT NULL UNIQUE,
    limit_paise INTEGER NOT NULL CHECK (limit_paise > 0)
);
```

Store dates in ISO format (`YYYY-MM-DD`). This makes month filtering and
chronological sorting straightforward.

### 4.4 Repository operations

Implement database operations in the repository module:

``` python
add_transaction(transaction_data)
get_all_transactions()
get_transaction(transaction_id)
filter_transactions(month=None, transaction_type=None, category=None)
update_transaction(transaction_id, transaction_data)
delete_transaction(transaction_id)

set_monthly_budget(month, limit_paise)
get_monthly_budget(month)
get_month_transactions(month)
get_category_expense_totals(month)
```

Use parameterised SQL queries (`?` placeholders). Never build SQL by
concatenating user-entered values.

### 4.5 Service operations

The service layer should expose functions that both interfaces can call:

``` python
record_income(data)
record_expense(data)
list_transactions(filters=None)
edit_transaction(transaction_id, data)
remove_transaction(transaction_id)
get_monthly_summary(month)
get_category_summary(month)
save_budget(month, limit_paise)
get_budget_status(month)
```

The service validates input, calls the repository, and returns data or
raises a meaningful application-level error.

### 4.6 Month handling

Use a consistent month key such as `2026-11`.

To calculate a month summary: - Select transactions whose date begins
with the selected `YYYY-MM`. - Sum income and expense separately. -
Fetch the budget for that month. - Calculate the remaining budget and
status.

For reliable filtering, validate the month string rather than accepting
arbitrary text.

------------------------------------------------------------------------

## 5. Required packages and setup

### Packages

  -----------------------------------------------------------------------
  Package                 Purpose                 Installation
  ----------------------- ----------------------- -----------------------
  Tkinter                 Desktop GUI             Usually included with
                                                  standard Python

  sqlite3                 SQLite database access  Included with standard
                                                  Python

  datetime                Date validation and     Included with standard
                          handling                Python

  unittest                Unit testing            Included with standard
                                                  Python
  -----------------------------------------------------------------------

### `requirements.txt`

``` text
# No third-party packages required for the core project.
```

Tkinter and SQLite are standard-library modules, so they should not be
installed using pip.

### Check Tkinter

``` bash
python -m tkinter
```

A small test window should open.

On some Linux distributions, Tkinter may need to be installed through
the operating system package manager (for example, `python3-tk`). On
Windows, use a Python installation that includes Tcl/Tk support.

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

Run the applications:

``` bash
python main_cli.py
python main_gui.py
```

------------------------------------------------------------------------

## 6. Development sequence

### Day 1 --- Database, core logic, and CLI

1.  Create the project folders and virtual environment.
2.  Check that Tkinter is available.
3.  Create the SQLite connection module.
4.  Create the two database tables.
5.  Implement transaction add, list, update, and delete.
6.  Implement date, amount, category, and type validation.
7.  Implement income, expense, balance, and category calculations.
8.  Implement monthly budget creation and status.
9.  Build the CLI menu using service functions.
10. Test invalid amounts, invalid dates, missing budgets, and empty
    transaction lists.

**Day 1 completion condition:** The CLI application can manage
transactions and budgets, calculate summaries correctly, and retain data
after restart.

### Day 2 --- Tkinter GUI

1.  Create the main window.
2.  Add dashboard summary labels.
3.  Create a transaction form.
4.  Create the transaction table using `ttk.Treeview`.
5.  Add search/filter controls.
6.  Add edit and delete actions.
7.  Add monthly summary and category report views.
8.  Add the monthly budget form and status display.
9.  Connect buttons to the same service functions used by the CLI.
10. Refresh the dashboard and table after successful changes.

**Day 2 completion condition:** Every required CLI operation is
available in the GUI.

### Day 3 --- Testing and submission

1.  Test income and expense separately.
2.  Test invalid, zero, and negative amounts.
3.  Test invalid dates and missing fields.
4.  Test month filtering across two different months.
5.  Test budget not set, within budget, and over budget.
6.  Test update and delete effects on totals.
7.  Restart the application and verify persistence.
8.  Capture CLI and GUI screenshots.
9.  Record a 2--4 minute demonstration.
10. Complete the technical report.

If only two days are available, keep the GUI plain and skip charts. Do
not skip core calculations, validation, or parity testing.

------------------------------------------------------------------------

## 7. Test plan

  -----------------------------------------------------------------------
  Test ID                 Scenario                Expected result
  ----------------------- ----------------------- -----------------------
  EX-01                   Add valid income        Income transaction is
                                                  saved

  EX-02                   Add valid expense       Expense transaction is
                                                  saved

  EX-03                   Enter zero or negative  Validation error
                          amount                  

  EX-04                   Enter non-numeric       Validation error
                          amount                  

  EX-05                   Enter invalid date      Validation error

  EX-06                   View transactions       Saved transactions are
                                                  displayed

  EX-07                   Filter by month         Only selected month's
                                                  records appear

  EX-08                   Filter by category      Matching records appear

  EX-09                   Calculate monthly       Income, expenses, and
                          summary                 balance are correct

  EX-10                   Set monthly budget      Budget is saved for
                                                  that month

  EX-11                   Expenses below budget   Remaining budget is
                                                  positive

  EX-12                   Expenses exceed budget  Over-budget status is
                                                  displayed

  EX-13                   No budget exists        "Budget not set" is
                                                  displayed

  EX-14                   Update/delete           Summaries are
                          transaction             recalculated correctly

  EX-15                   Restart application     Previously saved
                                                  records remain

  EX-16                   Repeat tests in GUI     Same outcomes as CLI
  -----------------------------------------------------------------------

Test using known amounts. Example: income ₹10,000 and expenses ₹2,500 +
₹1,500 should produce expenses of ₹4,000 and a balance of ₹6,000.

------------------------------------------------------------------------

## 8. Demo video plan

Suggested 2--4 minute sequence:

1.  Introduce the purpose of the Expense Tracker.
2.  Show the CLI menu.
3.  Add an income transaction.
4.  Add two expense transactions in different categories.
5.  Display the monthly summary and category totals.
6.  Set a monthly budget and show its status.
7.  Open the Tkinter GUI.
8.  Show the same saved transactions in the GUI.
9.  Edit or delete a transaction and show the updated summary.
10. Restart the application to demonstrate persistence.

Do not spend most of the video explaining code. Demonstrate working
functionality.

------------------------------------------------------------------------

## 9. Technical report structure

1.  Title page
2.  Abstract
3.  Problem statement
4.  Objectives and scope
5.  Hardware and software requirements
6.  Tools and technologies
7.  System architecture
8.  Database design and table structure
9.  CLI design and implementation
10. Tkinter GUI design and implementation
11. Business logic and financial calculations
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
-   [ ] Income and expense transactions can be added.
-   [ ] Transactions can be viewed, searched, updated, and deleted.
-   [ ] Monthly summaries are correct.
-   [ ] Category-wise expense totals are correct.
-   [ ] Monthly budget can be set and checked.
-   [ ] Invalid input is handled without crashing.
-   [ ] Money is stored consistently as integer paise.
-   [ ] Data persists after restart.
-   [ ] CLI and GUI feature parity is verified.
-   [ ] Demo video and technical report are ready.

**Definition of done:** A user can manage transactions and monthly
budgets from either interface, and both interfaces show consistent
calculations from the same SQLite database.
