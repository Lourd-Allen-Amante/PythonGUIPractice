import sqlite3

DB_NAME = "users.db"

def get_connection():
    return sqlite3.connect(DB_NAME)

def create_users_table():
    conn = get_connection()
    cur = conn.cursor()

    cur.execute(""" 
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            firstName TEXT NOT NULL,
            lastName TEXT NOT NULL,
            username TEXT UNIQUE NOT NULL,
            salt TEXT NOT NULL,
            password_hash TEXT NOT NULL
        )
    """)

    conn.commit()
    conn.close()

def get_user(username):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute(
        "SELECT salt, password_hash "
        "FROM users "
        "WHERE username = ? ",
        (username, )
    )
    row = cur.fetchone()

    conn.close()
    return row

def create_user(firstName, lastName, username, salt, password_hash):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute(
        "INSERT INTO users("
        "firstName, lastName, username, salt, password_hash) "
        "VALUES(?,?,?,?,?)",
        (firstName, lastName, username, salt, password_hash)
    )

    conn.commit()
    conn.close()

