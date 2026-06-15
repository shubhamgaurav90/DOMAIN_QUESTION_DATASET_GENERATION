import pandas as pd
import sqlite3

df = pd.read_csv("dataset/questions.csv")

conn = sqlite3.connect("database.db")
cursor = conn.cursor()

for _, row in df.iterrows():

    try:
        cursor.execute(
            """
            INSERT INTO questions
            (question,difficulty,domain)
            VALUES (?,?,?)
            """,
            (
                row["question"],
                row["difficulty"],
                "Web Development"
            )
        )

    except sqlite3.IntegrityError:
        pass

conn.commit()
conn.close()

print("Questions Imported Successfully!")