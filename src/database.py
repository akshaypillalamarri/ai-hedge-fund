import sqlite3
import datetime

DB_NAME = "hedge_fund.db"

def init_db():
    """Creates the database table if it doesn't exist."""
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    c.execute('''
        CREATE TABLE IF NOT EXISTS analyses (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            date TEXT,
            ticker TEXT,
            report TEXT
        )
    ''')
    conn.commit()
    conn.close()

def save_analysis(ticker, report):
    """Saves a new analysis to the database."""
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    date = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    c.execute("INSERT INTO analyses (date, ticker, report) VALUES (?, ?, ?)", 
              (date, ticker, report))
    conn.commit()
    conn.close()

def get_recent_analyses():
    """Fetches the last 5 reports."""
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    c.execute("SELECT date, ticker, report FROM analyses ORDER BY id DESC LIMIT 5")
    rows = c.fetchall()
    conn.close()
    return rows