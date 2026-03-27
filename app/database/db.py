import sqlite3

def init_db():
    conn = sqlite3.connect("data/leads.db")
    c = conn.cursor()

    c.execute("""
    CREATE TABLE IF NOT EXISTS leads (
        id INTEGER PRIMARY KEY,
        name TEXT,
        website TEXT,
        email TEXT,
        issues TEXT
    )
    """)

    conn.commit()
    conn.close()