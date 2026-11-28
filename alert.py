import os, json, urllib.request, shutil, time

THRESHOLD = 80

def cpu_percent():
    def read():
        with open("/proc/stat") as f:
            values = list(map(int, f.readline().split()[1:]))
        idle = values[3] + values[4]
        return idle, sum(values)
    idle1, total1 = read()
    time.sleep(1)
    idle2, total2 = read()
    return (1 - (idle2 - idle1) / (total2 - total1)) * 100

def mem_percent():
    info = {}
    with open("/proc/meminfo") as f:
        for line in f:
            key, value = line.split(":", 1)
            info[key] = int(value.split()[0])
    return (info["MemTotal"] - info["MemAvailable"]) / info["MemTotal"] * 100

cpu = cpu_percent()
mem = mem_percent()
total, used, free = shutil.disk_usage("/")
disk = used / total * 100

alerts = []
if cpu > THRESHOLD:
    alerts.append(f"CPU  {cpu:.1f}%")
if mem > THRESHOLD:
    alerts.append(f"MEM  {mem:.1f}%")
if disk > THRESHOLD:
    alerts.append(f"DISK {disk:.1f}%")

if alerts:
    message = "使用率が80%を超えたよ\n" + "\n".join(alerts)
    data = json.dumps({"text": message}).encode()
    req = urllib.request.Request(os.environ["SLACK_WEBHOOK_URL"], data=data, headers={"Content-Type": "application/json"})
    print(urllib.request.urlopen(req).read().decode())
else:
    print(f"全部80%以下（CPU {cpu:.1f}% / MEM {mem:.1f}% / DISK {disk:.1f}%）")
