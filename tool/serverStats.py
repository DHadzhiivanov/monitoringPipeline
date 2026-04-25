import os
from datetime import datetime, timezone
import json
import psutil
import time
import sys
import requests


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


'''
def display_metrics(metrics):
    print(f"\n{'='*45}")
    print(f"  Host     : {metrics['hostname']}")
    print(f"  Timestamp: {metrics['timestamp']}")
    print(f"  Uptime   : {metrics['uptime_hours']} hours")
    print(f"{'='*45}")
    print(f"  CPU   [{get_status(metrics['cpu_percent'])}]")
    print(f"        Usage : {metrics['cpu_percent']}%")
    print(f"  RAM   [{get_status(metrics['ram_percent'])}]")
    print(
        f"        Used  : {metrics['ram_used_gb']} / {metrics['ram_total_gb']} GB ({metrics['ram_percent']}%)")
    print(
        f"              : {metrics['ram_used_mb']} / {metrics['ram_total_mb']} MB")
    print(f"  DISK  [{get_status(metrics['disk_percent'])}]")
    print(
        f"        Used  : {metrics['disk_used_gb']} / {metrics['disk_total_gb']} GB ({metrics['disk_percent']}%)")
    print(
        f"              : {metrics['disk_used_mb']} / {metrics['disk_total_mb']} MB")
    print(f"{'='*45}\n")
'''


REFRESH_INTERVAL = float(os.environ.get("REFRESH_INTERVAL", "2"))


def run_loop(refresh_interval=REFRESH_INTERVAL):
    try:
        while True:
            metrics = collect_metrics()
            response = requests.post(

                "http://localhost:5000/metrics",
                json=metrics
            )
            print(response.status_code)
            time.sleep(refresh_interval)
    except KeyboardInterrupt:
        print("\nExiting.")
        sys.exit(0)


if __name__ == '__main__':
    run_loop()
'''

log_dir = os.path.join("/", "var", "log")
log_file = os.path.join(log_dir, "syslog")

print(
    os.path.exists("/var/log/syslog"),
    os.path.isfile("/var/log/syslog"),
    os.path.isdir("/var/log"),
    os.path.getsize("/var/log/syslog"),
    os.path.basename("/var/log/syslog"),
    os.path.dirname("/var/log/syslog")
)


with open(log_file, "r") as file:
    for line in file:
        print(line.strip())

        

with os.scandir("/var/log") as entries:
    for entry in entries:
        print("Name: ", entry.name)
        print("Directory: ", entry.is_dir())
        print("File: ", entry.is_file())
        print("Size: ", entry.stat().st_size)
        print()

for root, dirs, files in os.walk("/var/log"):
    for filename in files:
        full_path = os.path.join(root, filename)
        print(full_path)
'''
