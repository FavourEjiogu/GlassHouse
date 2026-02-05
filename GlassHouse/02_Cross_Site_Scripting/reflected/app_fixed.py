# fix(xss): escape html output to prevent reflected xss
from flask import Flask, request, render_template_string
from markupsafe import escape

app = Flask(__name__)

@app.route('/')
def index():
    name = request.args.get('name', 'Guest')
    # SECURE: Escalating the input to html entities
    safe_name = escape(name)
    html = f"<h1>Hello {safe_name}</h1><p>This is the Secure Reflected XSS Lab.</p>"
    return render_template_string(html)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5003)
