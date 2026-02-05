# feat(xss): add reflected xss vulnerable search endpoint
from flask import Flask, request, render_template_string

app = Flask(__name__)

@app.route('/')
def index():
    name = request.args.get('name', 'Guest')
    # VULNERABLE: Direct string formatting into HTML
    html = f"<h1>Hello {name}</h1><p>Welcome to the Reflected XSS Lab.</p>"
    return render_template_string(html)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5003)
