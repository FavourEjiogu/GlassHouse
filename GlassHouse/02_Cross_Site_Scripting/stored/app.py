# feat(xss): add stored xss comment board endpoint
from flask import Flask, request, render_template_string
import sqlite3

app = Flask(__name__)

def init_db():
    conn = sqlite3.connect('comments.db', check_same_thread=False)
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS comments (id INTEGER PRIMARY KEY, content TEXT)''')
    conn.commit()
    return conn

conn = init_db()

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        comment = request.form.get('comment')
        c = conn.cursor()
        # VULNERABLE: Inserting unescaped input into the database
        c.execute("INSERT INTO comments (content) VALUES (?)", (comment,))
        conn.commit()
    
    c = conn.cursor()
    c.execute("SELECT content FROM comments")
    comments = c.fetchall()
    
    html = """
    <h1>Stored XSS Lab - Comment Wall</h1>
    <form method="POST">
        <textarea name="comment" placeholder="Leave a comment..."></textarea><br>
        <input type="submit" value="Post">
    </form>
    <hr>
    <ul>
        {% for comment in comments %}
            <li>{{ comment[0]|safe }}</li>
        {% endfor %}
    </ul>
    """
    return render_template_string(html, comments=comments)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5004)
