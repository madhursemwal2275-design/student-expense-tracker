# Student Expense Tracker

A menu-driven Python program that helps students record daily expenses, review them, see category-wise spending, and check spending against a monthly budget. Records are stored in a CSV file so they are kept between runs.

> Python Mini Project, **Computational Thinking and Programming** (2026CSAE100)
> School of Computer Science Engineering and Technology, Bennett University, Academic Year 2026–27

---

## Table of Contents

- [Problem Statement](#problem-statement)
- [Features](#features)
- [Tech Stack](#tech-stack)
- [Getting Started](#getting-started)
- [Usage](#usage)
- [Sample Input and Output](#sample-input-and-output)
- [How It Works](#how-it-works)
- [Project Structure](#project-structure)
- [Testing](#testing)
- [Screenshots](#screenshots)
- [Challenges and Learning](#challenges-and-learning)
- [Future Improvements](#future-improvements)
- [Team](#team)
- [References and Acknowledgements](#references-and-acknowledgements)
- [License](#license)

---

## Problem Statement

Students make frequent small purchases on food, transport, stationery and other needs. Without a systematic record, it is hard to see spending patterns or to know whether spending is within a monthly budget.

This project solves that with a simple command-line tool that records expenses, summarises them, and compares the total with the user's budget.

## Features

| Module | Description |
| --- | --- |
| **Add Expense** | Collects and validates date, category, description and amount, then saves to CSV. |
| **View Expenses** | Reads and displays all saved records. |
| **Expense Summary** | Calculates the overall total and category-wise totals. |
| **Budget Check** | Shows the remaining budget or the amount overspent. |
| **File Handling** | Creates, reads and appends to `expenses.csv`. |
| **Input Validation** | Checks dates, amounts and menu choices, and handles errors without crashing. |

## Tech Stack

- **Language:** Python 3
- **Libraries (standard library only):** `csv`, `os`, `datetime`
- **Storage:** CSV file (`expenses.csv`, created automatically on first run)

No third-party packages are needed.

## Getting Started

### Prerequisites

- Python 3 installed ([download](https://www.python.org/downloads/))

Check your version:

```bash
python --version
```

### Installation

```bash
# 1. Clone the repository
git clone https://github.com/<your-username>/student-expense-tracker.git

# 2. Go into the project folder
cd student-expense-tracker

# 3. Run the program
python student_expense_tracker.py
```

On some systems the command is `python3` instead of `python`.

## Usage

1. When the program starts, it creates `expenses.csv` (with column headings) if it does not exist.
2. Enter your **monthly budget** (a non-negative number).
3. Choose an option from the menu:

| Option | Action |
| --- | --- |
| Add | Enter a new expense (date, category, description, amount). |
| View | Display all saved expenses. |
| Summary | Show total spending, category-wise totals and budget status. |
| Exit | Quit the program. |

The menu repeats until you choose Exit.

## Sample Input and Output

Monthly budget of ₹5,000, with expenses Food ₹500 and Travel ₹300:

```text
Total expenses: ₹800.00
Food: ₹500.00
Travel: ₹300.00
Remaining budget: ₹4200.00
Budget status: Within budget
```

## How It Works

### Algorithm

1. Start and create the CSV file with headings if needed.
2. Enter a non-negative monthly budget.
3. Display the menu: Add, View, Summary, Exit.
4. **Add:** validate details and save the expense.
5. **View:** read and display saved records.
6. **Summary:** calculate total and category-wise spending.
7. Compare the total with the budget and show the remaining amount or overspending.
8. Repeat until Exit, then stop.

### Flow

```text
START → Create/check expenses.csv → Enter budget → Display menu → Read choice
   1: Add and validate expense → Save to CSV
   2: Read and display expenses
   3: Calculate totals → Compare with budget
   4: EXIT (any other input returns to the menu)
```

### Program Design

```text
Input → Validation → Expense Record → CSV File → Processing → Summary / Budget Status → Output
```

### Python Concepts Used

| Concept | Application |
| --- | --- |
| Variables / data types | Store the budget and expense fields. |
| Conditionals | Menu selection and budget decisions. |
| Loops | Repeat the menu and process records. |
| Functions | Separate program tasks. |
| Lists / dictionaries | Organise records and category totals. |
| File handling | CSV storage and retrieval. |
| Exception handling | Handle invalid input and file errors. |
| Libraries | `csv`, `os`, `datetime`. |

## Project Structure

```text
student-expense-tracker/
├── student_expense_tracker.py   # Main program
├── README.md                    # Project documentation
├── LICENSE                      # MIT License
├── requirements.txt             # Dependencies (none beyond the standard library)
├── .gitignore                   # Files Git should ignore
├── docs/
│   ├── Student_Expense_Tracker_Final_Report.docx
│   └── screenshots/             # Program screenshots used in this README
└── expenses.csv                 # Created at runtime (ignored by Git)
```

## Testing

Manual test cases:

| # | Test case | Expected result | Status |
| --- | --- | --- | --- |
| 1 | Budget ₹5,000; expenses ₹500 + ₹300 | Total ₹800; remaining ₹4,200 | ⬜ To be run |
| 2 | Budget ₹1,000; expense ₹1,000 | Remaining ₹0 | ⬜ To be run |
| 3 | Amount entered as `abc` | Invalid amount message; program continues | ⬜ To be run |
| 4 | Food ₹250; Travel ₹150 | Separate category totals | ⬜ To be run |
| 5 | Budget ₹500; expense ₹650 | ₹150 over budget | ⬜ To be run |
| 6 | Invalid menu option | Error message; menu repeats | ⬜ To be run |

Update the Status column (✅ Pass / ❌ Fail) after running each test.

## Screenshots

Add screenshots to `docs/screenshots/` and update the file names below.

| Screen | Image |
| --- | --- |
| Program start and main menu | `docs/screenshots/01-main-menu.png` |
| Add expense and save confirmation | `docs/screenshots/02-add-expense.png` |
| View saved expenses | `docs/screenshots/03-view-expenses.png` |
| Expense summary and budget status | `docs/screenshots/04-summary.png` |
| Invalid amount handling | `docs/screenshots/05-invalid-amount.png` |

Once the images are added, show them like this:

```markdown
![Main menu](docs/screenshots/01-main-menu.png)
```

## Challenges and Learning

- Validating inputs (dates, amounts, menu choices).
- Keeping records consistent in the CSV file.
- Calculating category-wise totals.

Using functions, `try`/`except` blocks and CSV operations made the program easier to maintain and helped preserve records.

## Future Improvements

- Graphical user interface
- Charts of spending by category
- Search and filtering of expenses
- Exportable reports

## Team

| Name | Enrollment No. | Contribution |
| --- | --- | --- |
| Aditya Pratap Singh | S26CSEU3058 | Main program integration, menu logic, budget check and final report compilation. |
| Ishan | S26CSEU3068 | Expense input and validation, CSV file handling, and saving/retrieving expense records. |
| Madhur Krishn Semwal | S26CSEU3067 | Testing expense summaries and budget cases, checking invalid inputs, and preparing the flowchart and screenshots. |

Batch / Section: 84/42

## References and Acknowledgements

- [Python `csv` documentation](https://docs.python.org/3/library/csv.html)
- [Python `datetime` documentation](https://docs.python.org/3/library/datetime.html)
- Bennett University Computational Thinking and Programming project-report format
- AI assistance was used for planning and drafting, acknowledged as per course rules.

## License

This project is licensed under the MIT License. See the [LICENSE](LICENSE) file for details.
