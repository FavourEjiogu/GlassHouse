# feat(ssrf): add vulnerable url fetch endpoint
from flask import Flask, request
import urllib.request

app = Flask(__name__)

@app.route('/')
def fetch():
    url = request.args.get('url')
    if not url:
        return "Please provide a url parameter: /?url=http://example.com"
    
    try:
        # VULNERABLE: Unrestricted URL fetch
        req = urllib.request.urlopen(url)
        return req.read()
    except Exception as e:
        return str(e)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5012)
