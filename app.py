import random
import time

from flask import Flask, jsonify

app = Flask(__name__)


@app.get("/hello")
def hello():
    time.sleep(random.uniform(0.05, 0.2))  # simulate some work
    return jsonify(message="hello")


if __name__ == "__main__":
    app.run(port=5000, threaded=True)
