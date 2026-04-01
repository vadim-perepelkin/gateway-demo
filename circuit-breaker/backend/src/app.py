import os
import random
import time

from flask import Flask, abort

app = Flask(__name__)

FAIL_RATE=float(os.environ.get('FAIL_RATE', '0.01'))

def do_staff():
    time.sleep(random.gammavariate(alpha=3, beta=.1))

@app.route('/probe')
def probe():
    if random.random() < FAIL_RATE:
        abort(500)
    else:
        do_staff()
    return "I'm ok!\n"

if __name__ == "__main__":
    app.run(host='0.0.0.0', port='80', debug=True)
