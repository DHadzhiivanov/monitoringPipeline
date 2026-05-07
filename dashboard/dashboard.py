from flask import Flask, render_template, redirect, url_for
import requests

app = Flask(__name__)

API_URL = "http://localhost:5000/metrics"


@app.route("/", methods=["GET"])
def index():
    try:
        response = requests.get(API_URL, timeout=5)
        metrics = response.json()
        latest = metrics[-1] if metrics else None
    except requests.exceptions.RequestException as e:
        # If API is down or unreachable
        print(f"Error fetching metrics: {e}")
        latest = None

    return render_template('index.html', metrics=latest)


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5050)
