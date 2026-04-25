from flask import Flask, request, jsonify

app = Flask(__name__)

metrics_storage = []
MAX_METRICS = 100


@app.route("/metrics", methods=["POST"])
def receive_metrics():

    data = request.get_json()
    metrics_storage.append(data)

    if len(metrics_storage) > MAX_METRICS:
        metrics_storage.pop(0)

    return jsonify({"status": "received"}), 200


@app.route("/metrics", methods=["GET"])
def get_metrics():

    return jsonify(metrics_storage)


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
