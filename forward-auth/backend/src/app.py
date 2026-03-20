from flask import Flask, abort, request, jsonify

app = Flask(__name__)

@app.route("/api/hello")
def hello():
    data = {}
    data['id'] = request.headers['X-Auth-UserId']
    data['login'] = request.headers['X-Auth-User']
    data['email'] = request.headers['X-Auth-Email']
    data['roles'] = request.headers['X-Auth-Roles']
    return jsonify(data)

if __name__ == "__main__":
    app.run(host='0.0.0.0', port='80', debug=True)
