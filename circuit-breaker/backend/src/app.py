import os
import random
import time

from flask import Flask, abort

app = Flask(__name__)

FAIL_RATE = 0.0

@app.route('/probe')
def probe():
    if random.random() < FAIL_RATE:
        abort(500)
    else:
        return "I'm ok!\n"

@app.route('/fail-rate/<float:fail_rate>')
def set_fail_rate(fail_rate):
    global FAIL_RATE
    if not (0.0 <= fail_rate <= 1.0):
        return abort(400, description="Fail rate must be between 0.0 and 1.0")

    FAIL_RATE = fail_rate

    return str(FAIL_RATE) + "\n"

if __name__ == "__main__":
    app.run(host='0.0.0.0', port='80', debug=True)
