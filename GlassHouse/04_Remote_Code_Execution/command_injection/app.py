# feat(rce): add command injection vulnerable ping endpoint
from flask import Flask, request
import os

app = Flask(__name__)

@app.route('/')
def index():
    ip = request.args.get('ip', '127.0.0.1')
    # VULNERABLE: Command Injection
    cmd = f"ping -c 1 {ip}"
    result = os.popen(cmd).read()
    return f"<pre>{result}</pre>"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5008)
