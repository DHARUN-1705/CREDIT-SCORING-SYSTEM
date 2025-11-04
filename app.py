from flask import Flask, render_template, request, redirect, url_for, send_file, jsonify
import sqlite3
from datetime import datetime
from io import BytesIO
import pandas as pd

app = Flask(__name__)
DB_NAME = "credit_data.db"
CSV_FILE = "applicants.csv"

def get_db():
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    with get_db() as db:
        db.execute("""
        CREATE TABLE IF NOT EXISTS applicants (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            income REAL,
            debt REAL,
            credit_history REAL,
            age REAL,
            score REAL,
            category TEXT,
            note TEXT,
            created_at TEXT
        )
        """)
init_db()

def ai_score_predictor(income, debt, credit_history, age):
    income_factor = min(income / 1000000, 1) * 30
    debt_factor = max(0, 30 - min(debt / 100000, 1) * 30)
    credit_factor = (credit_history / 10) * 30
    age_factor = (1 - abs(age - 35) / 70) * 10
    score = income_factor + debt_factor + credit_factor + age_factor

    if score >= 80:
        category, note = "Excellent", "Highly creditworthy"
    elif score >= 60:
        category, note = "Good", "Low risk"
    elif score >= 40:
        category, note = "Average", "Moderate risk"
    else:
        category, note = "Poor", "High risk – needs improvement"
    return round(score, 2), category, note

@app.route("/", methods=["GET"])
def index():
    name = request.args.get("name")
    if name:
        income = float(request.args.get("income", 0))
        debt = float(request.args.get("debt", 0))
        credit_history = float(request.args.get("credit_history", 0))
        age = float(request.args.get("age", 0))
        score, category, note = ai_score_predictor(income, debt, credit_history, age)

        db = get_db()
        db.execute("""
            INSERT INTO applicants (name, income, debt, credit_history, age, score, category, note, created_at)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (name, income, debt, credit_history, age, score, category, note, datetime.now().strftime("%Y-%m-%d %H:%M:%S")))
        db.commit()

        df = pd.read_sql_query("SELECT * FROM applicants", db)
        df.to_csv(CSV_FILE, index=False)

        return redirect(url_for("dashboard"))

    return render_template("index.html")

@app.route("/dashboard")
def dashboard():
    db = get_db()
    cur = db.execute("SELECT * FROM applicants ORDER BY created_at DESC")
    applicants = [dict(r) for r in cur.fetchall()]

    cur = db.execute("""
        SELECT category, COUNT(*) as cnt, AVG(score) as avg_score
        FROM applicants GROUP BY category
    """)
    rows = cur.fetchall()
    stats_map = {r["category"]: {"cnt": r["cnt"], "avg": round(r["avg_score"] or 0, 2)} for r in rows}

    categories = ["Excellent", "Good", "Average", "Poor"]
    counts = [stats_map.get(c, {"cnt": 0})["cnt"] for c in categories]
    avgs = [stats_map.get(c, {"avg": 0})["avg"] for c in categories]

    stats = {"categories": categories, "counts": counts, "averages": avgs}
    return render_template("dashboard.html", applicants=applicants, stats=stats)

@app.route("/delete/<int:applicant_id>", methods=["DELETE"])
def delete_applicant(applicant_id):
    db = get_db()
    db.execute("DELETE FROM applicants WHERE id = ?", (applicant_id,))
    db.commit()

    df = pd.read_sql_query("SELECT * FROM applicants", db)
    df.to_csv(CSV_FILE, index=False)

    return jsonify({"success": True})

@app.route("/export_csv")
def export_csv():
    db = get_db()
    df = pd.read_sql_query("SELECT * FROM applicants", db)
    output = BytesIO()
    df.to_csv(output, index=False)
    output.seek(0)
    return send_file(output, mimetype="text/csv", as_attachment=True, download_name="applicants.csv")

if __name__ == "__main__":
    app.run(debug=True)
