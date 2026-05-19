import os
import pyodbc
from flask import Flask, request, jsonify
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)

CONN_STR = os.getenv("AZURE_ODBC_CONN")
API_KEY = os.getenv("API_KEY")


def get_db():
    return pyodbc.connect(CONN_STR)


def check_api_key():
    """Returns True if the request carries a valid API key."""
    return request.headers.get("X-API-Key") == API_KEY


@app.route("/metrics", methods=["POST"])
def receive_metrics():
    if not check_api_key():
        return jsonify({"error": "Unauthorized"}), 401

    data = request.get_json()

    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO metrics (
            hostname, timestamp, cpu_percent,
            ram_total_gb, ram_used_gb, ram_percent,
            disk_total_gb, disk_used_gb, disk_percent,
            uptime_hours
        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """,
                   data["hostname"], data["timestamp"], data["cpu_percent"],
                   data["ram_total_gb"], data["ram_used_gb"], data["ram_percent"],
                   data["disk_total_gb"], data["disk_used_gb"], data["disk_percent"],
                   data["uptime_hours"]
                   )
    conn.commit()
    conn.close()

    return jsonify({"status": "received"}), 200


@app.route("/metrics", methods=["GET"])
def get_metrics():
    if not check_api_key():
        return jsonify({"error": "Unauthorized"}), 401

    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM metrics ORDER BY timestamp DESC")
    columns = [col[0] for col in cursor.description]
    rows = [dict(zip(columns, row)) for row in cursor.fetchall()]
    conn.close()

    return jsonify(rows), 200


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
