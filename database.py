import sqlite3
from datetime import datetime

def init_db():
    conn = sqlite3.connect('career_agent.db')
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS history 
                 (id INTEGER PRIMARY KEY, role TEXT, skills TEXT, roadmap TEXT, date TEXT)''')
    conn.commit()
    conn.close()

def save_analysis(role, skills, roadmap):
    conn = sqlite3.connect('career_agent.db')
    c = conn.cursor()
    c.execute("INSERT INTO history (role, skills, roadmap, date) VALUES (?, ?, ?, ?)",
              (role, skills, roadmap, str(datetime.now().date())))
    conn.commit()
    conn.close()

def get_history():
    conn = sqlite3.connect('career_agent.db')
    import pandas as pd
    df = pd.read_sql_query("SELECT role, skills, date FROM history ORDER BY id DESC", conn)
    conn.close()
    return df