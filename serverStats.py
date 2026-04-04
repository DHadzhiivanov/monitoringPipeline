import os
from datetime import datetime, timezone
import json
import psutil

os.name
os.getlogin
os.getcwd


def bytes_to_gb(bytes_value):
    gb = bytes_value / (1024 ** 3)
    return round(gb, 2)


def bytes_to_mb(bytes_value):
    mb = bytes_value / (1024 ** 2)
    return round(mb, 2)


def collect_metrics():
    if os.name == 'nt':
        hostname = os.environ['COMPUTERNAME']
    else:
        hostname = os.uname().nodename

    timestamp = datetime.now(timezone.utc).strftime("%Y/%M/%D, %H:%M:%S")
    cpu_percent = psutil.cpu_percent(interval=1)
    ram_total = psutil.virtual_memory().total
    ram_used = psutil.virtual_memory().used
    ram_percent = psutil.virtual_memory().percent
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
        "ram_total_gb": bytes_to_gb(ram_total),
        "ram_total_mb": bytes_to_mb(ram_total),
        "ram_used_gb": bytes_to_gb(ram_used),
        "ram_used_mb": bytes_to_mb(ram_used),
        "ram_percent": ram_percent,
        "disk_total_gb": bytes_to_gb(disk.total),
        "disk_total_mb": bytes_to_mb(disk.total),
        "disk_percent": disk.percent,
        "uptime_hours": uptime_hours
    }


class Server:
    def __init__(self, hostname, cpu, ram_total, ram_used):
        self.hostname = hostname
        self.cpu = cpu
        self.ram_total = ram_total
        self.ram_used = ram_used

    @property
    def ram_percent(self):
        return round((self.ram_used / self.ram_total) * 100, 1)

    @property
    def ram_percent_free(self):
        return round(((self.ram_total - self.ram_used) / self.ram_total) * 100, 1)

    @property
    def ram_free(self):
        return self.ram_total - self.ram_used


def check_status(servers):
    for server in servers:
        if server.cpu > 90:
            cpu_status = "CRITICAL"
        elif server.cpu > 70:
            cpu_status = "WARNING"
        else:
            cpu_status = "OK"

        if server.ram_percent > 90:
            ram_status = "CRITICAL"
        elif server.ram_percent > 70:
            ram_status = "WARNING"
        else:
            ram_status = "OK"

        print(f"Checking server: {server.hostname}")
        print(f"  CPU  [{cpu_status}] | {server.cpu}%")
        print(
            f"  RAM  [{ram_status}] | {server.ram_used}/{server.ram_total}GB ({server.ram_percent}%) | FREE ({server.ram_percent_free}%)")
        print("---")


servers = [
    Server("webServer", 31.5, 16, 5),
    Server("fileServer", 79.9, 8, 3),
    Server("addc01", 16.6, 8, 7),
    Server("dns01", 92.1, 8, 2),
]

check_status(servers)
