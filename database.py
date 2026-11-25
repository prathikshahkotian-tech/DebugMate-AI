import sqlite3

DATABASE = "debugmate.db"


def create_table():
    connection = sqlite3.connect(DATABASE)

    connection.execute("""
        CREATE TABLE IF NOT EXISTS debug_history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            language TEXT NOT NULL,
            code TEXT NOT NULL,
            result TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    connection.commit()
    connection.close()


def save_history(language, code, result):
    connection = sqlite3.connect(DATABASE)

    connection.execute(
        "INSERT INTO debug_history (language, code, result) VALUES (?, ?, ?)",
        (language, code, result)
    )

    connection.commit()
    connection.close()


def get_history():
    connection = sqlite3.connect(DATABASE)
    connection.row_factory = sqlite3.Row

    rows = connection.execute(
        "SELECT * FROM debug_history ORDER BY id DESC"
    ).fetchall()

    connection.close()

    return [dict(row) for row in rows]