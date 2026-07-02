# Finance Assistant

Finance Assistant is a complete, full-stack personal finance application. It enables users to securely log in, record incomes and expenses, enforce monthly category budgets, analyze spending trends through interactive HTML5 and Chart.js graphical charts, and receive smart rule-based financial advice.

## Project Structure

```
finance_assistant/
│
├── app.py                     # Main application factory & server entrypoint
├── config.py                  # Database & session environment configurations
├── requirements.txt           # Python application dependencies
├── README.md                  # Setup & execution guidelines
├── finance.db                 # SQLite database storage (Generated on startup)
│
├── models/                    # SQLAlchemy database schema models
│   ├── __init__.py
│   ├── user.py
│   ├── transaction.py
│   └── budget.py
│
├── routes/                    # Flask blueprints routing controllers
│   ├── __init__.py
│   ├── auth_routes.py
│   ├── dashboard_routes.py
│   ├── income_routes.py
│   ├── expense_routes.py
│   ├── budget_routes.py
│   ├── report_routes.py
│   └── assistant_routes.py
│
├── utils/                     # Analytics calculations & helper scripts
│   ├── __init__.py
│   ├── analytics.py
│   ├── recommendations.py
│   └── helpers.py
│
├── templates/                 # Jinja HTML views
│   ├── base.html
│   ├── index.html
│   ├── login.html
│   ├── register.html
│   ├── dashboard.html
│   ├── add_income.html
│   ├── add_expense.html
│   ├── transactions.html
│   ├── budgets.html
│   ├── reports.html
│   └── assistant.html
│
└── static/                    # Frontend styling sheet and JavaScript
    ├── css/
    │   └── style.css
    ├── js/
    │   └── script.js
    └── images/
```

## System Requirements

- Python 3.8 or higher
- SQLite 3 (Standard default package)
- Web browser (Chrome, Edge, Firefox or Safari)

## Quick Start Guide

### Step 1: Install Dependencies

Open a command shell or terminal in the project root directory and execute the following:

```bash
pip install -r requirements.txt
```

### Step 2: Run the Application Server

Start the local Flask development server:

```bash
python app.py
```

The server will automatically compile the SQLite database structures inside `finance.db` and listen for requests on your local server:
[http://127.0.0.1:5000/](http://127.0.0.1:5000/)

---

## Core Features & Operations

### 1. User Security & Onboarding
- **Register**: Set a username and email. User password is encrypted via PBKDF2 hash encryption.
- **Login**: Handles Flask session cookie generation. Secures all dashboard endpoints via a `@login_required` decorator.

### 2. Transaction Logger
- Log cash incomes (`Salary`, `Freelance`, `Investments`, etc.) or outflows (`Food`, `Shopping`, `Travel`, `Bills`, etc.).
- Delete or modify logged transactions directly from the transaction log interface.

### 3. Dynamic Category Budgets
- Pin maximum monthly spending totals for categories (e.g. limit Food expenses to `$150.00`).
- Dashboard and budget page render cautionary alerts or red warning bars if spending approaches or exceeds the budget.

### 4. Interactive Trend Reports
- **Pie Charts**: Show percentage allocation of expenses dynamically.
- **Bar Charts**: Compare month-to-month income vs total expenses.
- **Savings Trends**: Graph lines tracking net savings changes.

### 5. Automated Financial Assistant
Rule-based AI panels check:
- Over-budget spending.
- Month-over-month category expansions.
- Critical low-savings warnings.
- Targets categories for reduction (like entertainment).

---

## Development & Test

We have included a test suite verification bundle `verify.py`. To programmatically confirm correct relational mapping integrity, hashing checks, and logic warnings calculations, run:

```bash
python verify.py
```
