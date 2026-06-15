from flask import Flask, render_template, request, redirect, jsonify
import sqlite3

app = Flask(__name__)

@app.route("/")
def home():

    conn = sqlite3.connect("database.db")
    cursor = conn.cursor()

    cursor.execute("""
        SELECT *
        FROM questions
        ORDER BY id DESC
    """)

    questions = cursor.fetchall()

    total = len(questions)

    easy = len([q for q in questions if q[2] == "Easy"])
    medium = len([q for q in questions if q[2] == "Medium"])
    hard = len([q for q in questions if q[2] == "Hard"])

    conn.close()

    return render_template(
        "index.html",
        questions=questions,
        total=total,
        easy=easy,
        medium=medium,
        hard=hard
    )

@app.route("/add", methods=["POST"])
def add_question():

    question = request.form["question"].strip()
    difficulty = request.form["difficulty"]
    domain = request.form["domain"]

    conn = sqlite3.connect("database.db")
    cursor = conn.cursor()

    try:
        cursor.execute("""
            INSERT INTO questions
            (question,difficulty,domain)
            VALUES (?,?,?)
        """, (
            question,
            difficulty,
            domain
        ))

        conn.commit()

    except sqlite3.IntegrityError:
        conn.close()
        return redirect("/")

    conn.close()

    return redirect("/")

@app.route("/delete/<int:id>")
def delete_question(id):

    conn = sqlite3.connect("database.db")
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM questions WHERE id=?",
        (id,)
    )

    conn.commit()
    conn.close()

    return redirect("/")

@app.route("/search")
def search():

    search_term = request.args.get("q", "")

    conn = sqlite3.connect("database.db")
    cursor = conn.cursor()

    cursor.execute("""
        SELECT *
        FROM questions
        WHERE question LIKE ?
        ORDER BY id DESC
    """, (f"%{search_term}%",))

    questions = cursor.fetchall()

    conn.close()

    return jsonify(questions)

@app.route("/export")
def export():

    conn = sqlite3.connect("database.db")
    cursor = conn.cursor()

    cursor.execute("""
        SELECT question,difficulty,domain
        FROM questions
    """)

    questions = cursor.fetchall()

    conn.close()

    with open(
        "dataset/questions_export.csv",
        "w",
        encoding="utf-8"
    ) as file:

        file.write(
            "question,difficulty,domain\n"
        )

        for q in questions:

            file.write(
                f'"{q[0]}",{q[1]},{q[2]}\n'
            )

    return redirect("/")

if __name__ == "__main__":
    app.run(debug=True)