import uuid

from flask import Flask, abort, request

app = Flask(__name__)

class User:
    def __init__(self, id, login, password, email, roles):
        self.id = id
        self.login = login
        self.password = password
        self.email = email
        self.roles = roles

users = {"gleb": User(1, "gleb", "pass1", "gleb@mail.ru", ["admin"]),
         "ivan": User(2, "ivan", "pass2", "ivan@mail.ru", ["user"])}

sessions = {}

@app.route("/login", methods=["POST"])
def login():
    request_data = request.get_json()
    login = request_data['login']
    password = request_data['password']
    if login in users and users[login].password == password:
        session_id = str(uuid.uuid4())
        sessions[session_id] = users[login]
        response = app.make_response({"status": "ok"})
        response.set_cookie("session_id", session_id, httponly=True)
        return response
    else:
        abort(401)

@app.route("/auth")
def auth():
    if 'session_id' in request.cookies:
        session_id = request.cookies['session_id']
        if session_id in sessions:
            user = sessions[session_id]
            response = app.make_response({"status": "ok"})
            response.headers['X-Auth-UserId'] = str(user.id)
            response.headers['X-Auth-User'] = user.login
            response.headers['X-Auth-Email'] = user.email
            response.headers['X-Auth-Roles'] = ','.join(user.roles)
            return response
    abort(401)

if __name__ == "__main__":
    app.run(host='0.0.0.0', port='80', debug=True)
