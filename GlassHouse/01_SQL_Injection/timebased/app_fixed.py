# fix(sqli): implement parameterized query to prevent time-based sqli
from flask import Flask, request
import sqlite3

app = Flask(__name__)

def init_db():
    conn = sqlite3.connect(':memory:', check_same_thread=False)
    c = conn.cursor()
    c.execute('''CREATE TABLE users (id INTEGER PRIMARY KEY, username TEXT, secret TEXT)''')
    c.execute("INSERT INTO users (username, secret) VALUES ('admin', 'supersecret')")
    conn.commit()
    return conn

conn = init_db()

@app.route('/')
def index():
    user_id = request.args.get('id', '1')
    try:
        # SECURE: Using parameterized queries
        query = "SELECT username FROM users WHERE id = ?"
        c = conn.cursor()
        c.execute(query, (user_id,))
        c.fetchone()
        return "Query finished"
    except:
        return "Query finished"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5021)
