# feat(xss): add dom-based xss vulnerable client-side rendering
from flask import Flask

app = Flask(__name__)

@app.route('/')
def index():
    return '''
    <html>
    <head><title>DOM XSS Lab</title></head>
    <body style="font-family: sans-serif; background: #121212; color: #fff; padding: 2rem;">
        <h1>DOM XSS Lab: The Hash Trap</h1>
        <p>This page uses JavaScript to render your content directly from the URL hash.</p>
        <div id="greeting" style="padding: 1rem; border: 1px solid #333; border-radius: 8px;"></div>
        
        <script>
            // VULNERABLE: The 'innerHTML' property is a dangerous sink
            const hash = decodeURIComponent(window.location.hash.substring(1));
            if (hash) {
                document.getElementById('greeting').innerHTML = "Welcome, " + hash;
            } else {
                document.getElementById('greeting').innerText = "Enter your name in the hash (e.g., #Favour)";
            }
        </script>
    </body>
    </html>
    '''

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5006)
