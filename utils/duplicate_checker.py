import sqlite3

def is_duplicate(question):

    conn = sqlite3.connect("database.db")
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM questions WHERE LOWER(question)=LOWER(?)",
        (question,)
    )

    result = cursor.fetchone()

    conn.close()

    return result is not None