hostname = "webServer"
cpu = 37.6
ramTotal = 16
ramUsed = 9
online = "online"
offline = "offline"
status = online


def cpuAlert():
    if cpu > 90:
        print("ALERT: CPU is critical!")
    elif cpu > 70:
        print("WARNING: CPU is high")
    else:
        print("OK: CPU is normal")


print(f"Server {hostname} is {status}")
print(
    f"Statistics: \n CPU%: {cpu} \n RAM: {ramTotal} | USED {ramUsed} \n Status: {cpuAlert}"
)
