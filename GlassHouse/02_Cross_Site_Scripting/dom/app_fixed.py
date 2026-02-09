# fix(xss): use textContent instead of innerHTML to fix dom xss
from flask import Flask

app = Flask(__name__)

@app.route('/')
def index():
    return '''
    <html>
    <head><title>DOM XSS Lab (Secure)</title></head>
    <body style="font-family: sans-serif; background: #121212; color: #fff; padding: 2rem;">
        <h1>DOM XSS Lab: The Secure Hash</h1>
        <p>This version uses textContent to neutralize any scripts in the hash.</p>
        <div id="greeting" style="padding: 1rem; border: 1px solid #333; border-radius: 8px;"></div>
        
        <script>
            // SECURE: textContent treats all input as plain text
            const hash = decodeURIComponent(window.location.hash.substring(1));
            if (hash) {
                document.getElementById('greeting').textContent = "Welcome, " + hash;
            } else {
                document.getElementById('greeting').innerText = "Enter your name in the hash (e.g., #Favour)";
            }
        </script>
    </body>
    </html>
    '''

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5006)
