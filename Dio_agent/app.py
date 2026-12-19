import sqlite3

def login(username, password):
    conn = sqlite3.connect("usuarios.db")
    cursor = conn.cursor()
    # Vulnerável a SQL Injection
    query = f"SELECT * FROM users WHERE username = '{username}' AND password = '{password}'"
    cursor.execute(query)
    return cursor.fetchone()
