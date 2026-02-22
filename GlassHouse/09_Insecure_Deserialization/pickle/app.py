# feat(deserialization): add unsafe pickle deserialization endpoint
from flask import Flask, request
import pickle
import base64

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        data = request.form.get('data')
        try:
            # VULNERABLE: Unpickling untrusted data
            obj = pickle.loads(base64.b64decode(data))
            return f"Deserialized: {obj}"
        except Exception as e:
            return str(e)
    return '''
        <form method="POST">
            Base64 Pickled Data: <input type="text" name="data">
            <button type="submit">Deserialize</button>
        </form>
    '''

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5013)
