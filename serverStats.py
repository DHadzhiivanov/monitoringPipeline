import os
import datetime
import json
import psutil

# Testing this new branch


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

# adding new feature testing
