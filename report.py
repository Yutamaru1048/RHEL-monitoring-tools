import os, json, urllib.request, shutil, time

def cpu_percent():
    def read():
        with open("/proc/stat") as f:
            values = list(map(int, f.readline().split()[1:]))
        return values[3] + values[4], sum(values)
    idle1, total1 = read()
    time.sleep(1)
    idle2, total2 = read()
    return (1 - (idle2 - idle1) / (total2 - total1)) * 100

info = {}
with open("/proc/meminfo") as f:
    for line in f:
        k, v = line.split(":", 1)
        info[k] = int(v.split()[0])
mem_total = info["MemTotal"] / 1024 / 1024
mem_used = (info["MemTotal"] - info["MemAvailable"]) / 1024 / 1024
mem_percent = mem_used / mem_total * 100

total, used, free = shutil.disk_usage("/")
disk_percent = used / total * 100

message = (
    "RHELのPythonから通知だよ\n```\n"
    f"CPU  {cpu_percent():5.1f}%\n"
    f"MEM  {mem_percent:5.1f}%  (used {mem_used:.1f} / {mem_total:.1f} GB)\n"
    f"DISK {disk_percent:5.1f}%  (free {free // (1024**3)} GB)\n```"
)
print(message)
url = os.environ["SLACK_WEBHOOK_URL"]
data = json.dumps({"text": message}).encode()
req = urllib.request.Request(url, data=data, headers={"Content-Type": "application/json"})
print(urllib.request.urlopen(req).read().decode())
