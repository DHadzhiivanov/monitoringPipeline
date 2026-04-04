class Server:
    def __init__(self, hostname, cpu, ram_total, ram_used):
        self.hostname = hostname
        self.cpu = cpu
        self.ramTotal = ram_total
        self.ramUsed = ram_used


def check_status(servers):
    for server in servers:
        if server.cpu >= 90:
            status = "ALERT: CPU is critical!"
        elif server.cpu >= 70:
            status = "WARNING: CPU is high"
        else:
            status = "OK: CPU is normal"

        print(
            f"Checking server: {server.hostname} \n [{status}] | CPU: {server.cpu}% | RAM: {server.ram_used}/{server.ram_total}GB"
        )


servers = [
    Server("webServer", 31.5, 16, 5),
    Server("fileServer", 79.9, 8, 3),
    Server("addc01", 16.6, 8, 2),
    Server("dns01", 92.1, 8, 2),
]

check_status(servers)
