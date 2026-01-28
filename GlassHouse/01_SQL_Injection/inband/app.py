# feat(sqli): add vulnerable inband sqli endpoint
from flask import Flask, request
import sqlite3

app = Flask(__name__)

def init_db():
    conn = sqlite3.connect(':memory:', check_same_thread=False)
    c = conn.cursor()
    c.execute('''CREATE TABLE users (id INTEGER PRIMARY KEY, username TEXT, secret TEXT)''')
    c.execute("INSERT INTO users (username, secret) VALUES ('admin', 'supersecret')")
    c.execute("INSERT INTO users (username, secret) VALUES ('user1', 'password123')")
    conn.commit()
    return conn

conn = init_db()

@app.route('/')
def index():
    user_id = request.args.get('id', '1')
    try:
        # VULNERABLE
        query = f"SELECT username FROM users WHERE id = {user_id}"
        c = conn.cursor()
        c.execute(query)
        res = c.fetchall()
        return f"User info: {res}"
    except Exception as e:
        return str(e)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5001)
