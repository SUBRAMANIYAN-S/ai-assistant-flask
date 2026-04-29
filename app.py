"""Expense Tracker — Flask web application backed by MSSQL."""

from datetime import date

from flask import Flask, flash, redirect, render_template, request, url_for

from db import get_connection, init_db

app = Flask(__name__)
app.secret_key = "expense-tracker-secret-key"

EXPENSE_TYPES = ["Food", "Veg", "Others"]
PAYMENT_METHODS = ["UPI", "Credit", "Bank"]


@app.before_request
def _ensure_table():
    """Create the table on the very first request (lazy init)."""
    if not getattr(app, "_db_ready", False):
        try:
            init_db()
        except Exception as exc:
            app.logger.warning("DB init skipped: %s", exc)
        app._db_ready = True


# ── List ────────────────────────────────────────────────────────────────────

@app.route("/")
def index():
    """Show all expense transactions."""
    try:
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(
            "SELECT TransactionNo, TransactionDate, ExpenseType, SpendAt, Amount "
            "FROM ExpenseTransactions ORDER BY TransactionNo DESC"
        )
        rows = cursor.fetchall()
        conn.close()
    except Exception as exc:
        flash(f"Database error: {exc}", "danger")
        rows = []
    return render_template(
        "index.html",
        rows=rows,
        expense_types=EXPENSE_TYPES,
        payment_methods=PAYMENT_METHODS,
    )


# ── Add ─────────────────────────────────────────────────────────────────────

@app.route("/add", methods=["GET", "POST"])
def add():
    """Add a new expense transaction."""
    if request.method == "POST":
        txn_date = request.form.get("txn_date") or date.today().isoformat()
        expense_type = request.form["expense_type"]
        spend_at = request.form["spend_at"]
        amount = request.form["amount"]
        try:
            conn = get_connection()
            conn.execute(
                "INSERT INTO ExpenseTransactions "
                "(TransactionDate, ExpenseType, SpendAt, Amount) VALUES (?, ?, ?, ?)",
                (txn_date, expense_type, spend_at, float(amount)),
            )
            conn.commit()
            conn.close()
            flash("Expense added successfully!", "success")
        except Exception as exc:
            flash(f"Error: {exc}", "danger")
        return redirect(url_for("index"))

    return render_template(
        "add.html",
        today=date.today().isoformat(),
        expense_types=EXPENSE_TYPES,
        payment_methods=PAYMENT_METHODS,
    )


# ── Edit ────────────────────────────────────────────────────────────────────

@app.route("/edit/<int:txn_no>", methods=["GET", "POST"])
def edit(txn_no):
    """Edit an existing expense transaction."""
    conn = get_connection()
    if request.method == "POST":
        txn_date = request.form.get("txn_date") or date.today().isoformat()
        expense_type = request.form["expense_type"]
        spend_at = request.form["spend_at"]
        amount = request.form["amount"]
        try:
            conn.execute(
                "UPDATE ExpenseTransactions "
                "SET TransactionDate=?, ExpenseType=?, SpendAt=?, Amount=? "
                "WHERE TransactionNo=?",
                (txn_date, expense_type, spend_at, float(amount), txn_no),
            )
            conn.commit()
            flash("Expense updated successfully!", "success")
        except Exception as exc:
            flash(f"Error: {exc}", "danger")
        finally:
            conn.close()
        return redirect(url_for("index"))

    try:
        cursor = conn.cursor()
        cursor.execute(
            "SELECT TransactionNo, TransactionDate, ExpenseType, SpendAt, Amount "
            "FROM ExpenseTransactions WHERE TransactionNo=?",
            (txn_no,),
        )
        row = cursor.fetchone()
        conn.close()
    except Exception as exc:
        flash(f"Error: {exc}", "danger")
        conn.close()
        return redirect(url_for("index"))

    if not row:
        flash("Transaction not found.", "warning")
        return redirect(url_for("index"))

    return render_template(
        "edit.html",
        row=row,
        expense_types=EXPENSE_TYPES,
        payment_methods=PAYMENT_METHODS,
    )


# ── Delete ──────────────────────────────────────────────────────────────────

@app.route("/delete/<int:txn_no>", methods=["POST"])
def delete(txn_no):
    """Delete an expense transaction."""
    try:
        conn = get_connection()
        conn.execute(
            "DELETE FROM ExpenseTransactions WHERE TransactionNo=?", (txn_no,)
        )
        conn.commit()
        conn.close()
        flash("Expense deleted.", "info")
    except Exception as exc:
        flash(f"Error: {exc}", "danger")
    return redirect(url_for("index"))


# ── Run ─────────────────────────────────────────────────────────────────────

if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5000)
