from flask import Flask

app = Flask(__name__)


@app.route("/")
def metrics():
    return "<p>Metric Ton</p>"
