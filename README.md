# Expense Tracker

A simple Flask web application for tracking daily expenses, backed by Microsoft SQL Server.

## Features

- **Add** expense transactions (date, type, payment method, amount)
- **View** all expenses in a table
- **Edit** existing expenses
- **Delete** expenses
- Auto-generated transaction numbers
- Responsive UI

## Prerequisites

- Python 3.9+
- Microsoft SQL Server (Express or higher)
- ODBC Driver 17 for SQL Server

## Setup

1. **Install dependencies:**

   ```bash
   pip install -r requirements.txt
   ```

2. **Configure database connection** (optional — defaults below):

   | Environment Variable        | Default                        |
   |-----------------------------|--------------------------------|
   | `MSSQL_DRIVER`              | `ODBC Driver 17 for SQL Server`|
   | `MSSQL_SERVER`              | `localhost\SQLEXPRESS`         |
   | `MSSQL_DATABASE`            | `COSTING`                      |
   | `MSSQL_USER`                | `sa`                           |
   | `MSSQL_PASSWORD`            | *(must be set)*                |
   | `MSSQL_TRUSTED_CONNECTION`  | `no`                           |

   Set `MSSQL_TRUSTED_CONNECTION=yes` to use Windows Authentication instead of SQL login.

3. **Create the database** (if it doesn't exist):

   ```sql
   CREATE DATABASE COSTING;
   ```

   The `ExpenseTransactions` table is created automatically on first request, or you can run `schema.sql` manually.

4. **Run the application:**

   ```bash
   python app.py
   ```

   Open [http://localhost:5000](http://localhost:5000) in your browser.

## Project Structure

```
ai-assistant-flask/
├── app.py               # Flask application (routes)
├── db.py                # Database connection helper
├── schema.sql           # SQL script to create tables
├── requirements.txt     # Python dependencies
├── templates/
│   ├── base.html        # Base layout
│   ├── index.html       # Expense list
│   ├── add.html         # Add expense form
│   └── edit.html        # Edit expense form
└── static/
    └── style.css        # Stylesheet
```
