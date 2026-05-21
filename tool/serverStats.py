import os
from datetime import datetime, timezone
import json
import psutil
import time
import sys
import requests
from dotenv import load_dotenv


load_dotenv()


def bytes_to_gb(bytes_value):
    gb = bytes_value / (1024 ** 3)
    return round(gb, 2)


def bytes_to_mb(bytes_value):
    mb = bytes_value / (1024 ** 2)
    return round(mb, 2)


def get_status(percent, warn_threshold=70, critical_threshold=90):
    if percent >= critical_threshold:
        return "CRITICAL"
    elif percent >= warn_threshold:
        return "WARNING"
    return "OK"


def collect_metrics():
    if os.name == 'nt':
        hostname = os.environ['COMPUTERNAME']
    else:
        hostname = os.uname().nodename

    timestamp = datetime.now(timezone.utc).strftime("%Y/%m/%d, %H:%M:%S")
    cpu_percent = psutil.cpu_percent()
    ram = psutil.virtual_memory()
    disk_path = 'C:\\' if os.name == 'nt' else '/'
    disk = psutil.disk_usage(disk_path)
    boot_timestamp = psutil.boot_time()
    boot_time = datetime.fromtimestamp(boot_timestamp, timezone.utc)
    uptime = datetime.now(timezone.utc) - boot_time
    uptime_hours = round(uptime.total_seconds() / 3600, 1)

    return {
        "hostname": hostname,
        "timestamp": timestamp,
        "cpu_percent": cpu_percent,
        "ram_total_gb": bytes_to_gb(ram.total),
        "ram_total_mb": bytes_to_mb(ram.total),
        "ram_used_gb": bytes_to_gb(ram.used),
        "ram_used_mb": bytes_to_mb(ram.used),
        "ram_percent": ram.percent,
        "disk_total_gb": bytes_to_gb(disk.total),
        "disk_total_mb": bytes_to_mb(disk.total),
        "disk_used_gb": bytes_to_gb(disk.used),
        "disk_used_mb": bytes_to_mb(disk.used),
        "disk_percent": disk.percent,
        "uptime_hours": uptime_hours
    }


REFRESH_INTERVAL = float(os.environ.get("REFRESH_INTERVAL", "5"))


API_URL = os.environ.get("API_URL", "http://localhost:5000/metrics")
API_KEY = os.environ.get("API_KEY", "")


def run_loop(refresh_interval=REFRESH_INTERVAL):
    try:
        while True:
            metrics = collect_metrics()
            response = requests.post(
                API_URL,
                json=metrics,
                headers={"X-API-Key": API_KEY}
            )
            print(response.status_code)
            time.sleep(refresh_interval)
    except KeyboardInterrupt:
        print("\nExiting.")
        sys.exit(0)


if __name__ == '__main__':
    run_loop()
