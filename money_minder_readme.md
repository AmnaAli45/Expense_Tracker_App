# Money Minder - Personal Expense & Income Tracker

[![Python](https://img.shields.io/badge/Python-3.12-blue)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/Streamlit-Yes-green)](https://streamlit.io/)
[![SQLite](https://img.shields.io/badge/Database-SQLite-orange)](https://www.sqlite.org/)

---

## Table of Contents
- [Project Overview](#project-overview)
- [Features](#features)
- [Technologies Used](#technologies-used)
- [Installation](#installation)
- [Usage](#usage)
- [Screenshots](#screenshots)
- [Contributing](#contributing)
- [License](#license)

---

## Project Overview
**Money Minder** is a personal finance management application built using Python, Streamlit, Pandas, Matplotlib, Seaborn, and SQLite. It allows users to track daily income and expenses, visualize spending habits, and generate reports.

The project is designed to be **user-friendly** with a **login system**, a **dashboard**, and options to **add, edit, or delete transactions**.

---

## Features
- **User Authentication**: Secure login and signup system.
- **Expense & Income Management**: Add, edit, and delete income and expenses.
- **Dashboard**:
  - Daily expense and income visualization (line charts)
  - Category-wise distribution (pie/donut charts)
  - Stacked bar charts for detailed analysis
  - Total income, total expenses, and balance metrics
- **Export Reports**: Download income and expense reports as CSV.
- **Session Handling**: Maintains user session across pages.
- **Multi-page Navigation**: Separate pages for Dashboard, Income, and Expense management.

---

## Technologies Used
- **Python 3.12**
- **Streamlit** - Interactive web interface
- **Pandas** - Data manipulation and analysis
- **Matplotlib & Seaborn** - Data visualization
- **SQLite** - Database for storing user, income, and expense data

---

## Installation

1. Clone the repository:

```bash
git clone https://github.com/yourusername/money-minder.git
cd money-minder
```

2. Create a virtual environment (optional but recommended):

```bash
python -m venv venv
source venv/bin/activate  # For Linux/Mac
venv\Scripts\activate     # For Windows
```

3. Install dependencies:

```bash
pip install streamlit pandas matplotlib seaborn

```

4. Run the app:

```bash
streamlit run Login.py
```

---

## Usage

1. Open the app in your browser.
2. **Sign Up** if you are a new user.
3. **Log In** to access your Dashboard.
4. Add, edit, or delete income and expenses.
5. View visual reports on the dashboard.
6. Export reports using CSV download buttons.

---

## Screenshots

![Dashboard Screenshot](screenshots/Dashboard.png)
![Expense Screenshot](screenshots/Expenses.png)
![Income Screenshot](screenshots/income.png)


