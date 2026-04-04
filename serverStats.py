hostname = "webServer"
cpu = 37.2
ramTotal = 16
ramUsed = 9
status = "online"

cpuCritical = "ALERT: CPU is critical!"
cpuHigh = "WARNING: CPU is high"
cpuNormal = "OK: CPU is normal"


def cpuAlert():
    if cpu >= 90:
        return cpuCritical
    elif cpu >= 70:
        return cpuHigh
    else:
        return cpuNormal


print(f"Server {hostname} is {status}")
print(
    f"Statistics: \n CPU%: {cpu} \n RAM: {ramTotal} | USED {ramUsed} \n Status: {cpuAlert()}"
)

servers = ["fileServer", "webServer", "addc01", "dns01"]

for server in servers:
    print(f"Checking server: {server}")
