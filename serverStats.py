class Server:
    def __init__(self, hostname, cpu, ramTotal, ramUsed):
        self.hostname = hostname
        self.cpu = cpu
        self.ramTotal = ramTotal
        self.ramUsed = ramUsed


def cpuAlert(servers):
    for server in servers:
        if server.cpu >= 90:
            status = "ALERT: CPU is critical!"
        elif server.cpu >= 70:
            status = "WARNING: CPU is high"
        else:
            status = "OK: CPU is normal"

        print(
            f"Checking server: {server.hostname} \n [{status}] | CPU: {server.cpu}% | RAM: {server.ramUsed}/{server.ramTotal}GB"
        )


servers = [
    Server("fileServer", 31.5, 16, 5),
    Server("fileServer", 79.9, 8, 3),
    Server("addc01", 16.6, 8, 2),
    Server("dns01", 92.1, 8, 2),
]

cpuAlert(servers)
