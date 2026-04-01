from flask import Flask, abort

app = Flask(__name__)

@app.route('/hello')
def hello():
    return "Hello world!\n"

if __name__ == "__main__":
    app.run(host='0.0.0.0', port='80', debug=True)
