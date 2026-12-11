from flask import Flask

app = Flask(__name__)

@app.route('/')
def home():
    return "<h1>University Result Portal - v1</h1><p>Status: Live via CI/CD</p>"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
