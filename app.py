from flask import Flask
import os

app = Flask(__name__)


@app.route("/")
def hello():
    env = os.getenv("APP_ENV", "local")
    return f"Hello World from GitOps! env={env}\\n"


@app.route("/healthz")
def healthz():
    return "ok\\n", 200


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
