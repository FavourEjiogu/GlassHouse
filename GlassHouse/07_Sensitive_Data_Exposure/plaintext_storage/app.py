# feat(crypto): add plaintext password storage demonstration
from flask import Flask, jsonify
import sqlite3

app = Flask(__name__)

def init_db():
    conn = sqlite3.connect(':memory:')
    c = conn.cursor()
    c.execute('''CREATE TABLE users (id INTEGER, cc_number TEXT)''')
    # VULNERABLE: Storing Credit Card numbers in plaintext
    c.execute("INSERT INTO users VALUES (1, '4111-1111-1111-1111')")
    conn.commit()
    return conn

conn = init_db()

@app.route('/dump')
def dump():
    c = conn.cursor()
    c.execute("SELECT * FROM users")
    return jsonify(c.fetchall())

if __name__ == '__main__':
    # VULNERABLE: Running on HTTP without TLS
    app.run(host='0.0.0.0', port=5011)
