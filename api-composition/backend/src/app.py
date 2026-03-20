import json
from flask import Flask, abort, jsonify

app = Flask(__name__)

user1 = {"id": 1, "first_name": "Gleb", "last_name": "Petrov", "email": "gleb@mail.ru"}
user2 = {"id": 2, "first_name": "Ivan", "last_name": "Ivanov", "email": "ivan@mail.ru"}
users = {1 : user1, 2 : user2}

@app.route('/user/<int:user_id>')
def hello(user_id):
    if user_id in users:
        return jsonify(users[user_id])
    else:
        abort(404)

@app.route('/order-history')
def orders():
    with open('src/data/order-history.json', 'r') as file:
        order_history = json.load(file)
    return order_history

@app.route('/recommendations')
def recommendations():
    with open('src/data/recommendations.json', 'r') as file:
        recommendation_list = json.load(file)
    return recommendation_list

if __name__ == "__main__":
    app.run(host='0.0.0.0', port='80', debug=True)
