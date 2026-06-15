import sqlite3
import pandas as pd

def export_csv():

    conn = sqlite3.connect("database.db")

    query = """
    SELECT question, difficulty, domain
    FROM questions
    """

    df = pd.read_sql_query(query, conn)

    df.to_csv(
        "dataset/questions.csv",
        index=False
    )

    conn.close()

    return "CSV Exported Successfully"