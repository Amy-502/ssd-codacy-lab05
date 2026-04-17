import sqlite3
import os
import secrets

DB_PASSWORD = os.environ.get("DB_PASSWORD")

def get_user(username):
    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()
    query = "SELECT * FROM users WHERE username = ?"
    cursor.execute(query, (username,))
    return cursor.fetchall()


def generate_token():
    return str(secrets.randbelow(900000) + 100000)


print(get_user("admin"))
print(generate_token())
