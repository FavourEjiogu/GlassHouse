# fix(sqli): use parameterized query for blind sqli remediation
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
        res = c.fetchone()
        if res:
            return "User exists!"
        else:
            return "User not found!"
    except Exception as e:
        return f"An error occurred: {str(e)}", 500

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5011)
