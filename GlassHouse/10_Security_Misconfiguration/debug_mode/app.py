# feat(config): add flask debug mode misconfiguration demo
from flask import Flask
import os

app = Flask(__name__)

# VULNERABLE: Exposing debug mode in production which gives interactive traceback
app.config['DEBUG'] = True
os.environ['AWS_SECRET_KEY'] = 'AKIAIOSFODNN7EXAMPLE'

@app.route('/')
def index():
    return "App is running! Try /error to see a misconfiguration."

@app.route('/error')
def error():
    # VULNERABLE: Triggers an exception in debug mode, exposing env vars
    return 1 / 0

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5014)
