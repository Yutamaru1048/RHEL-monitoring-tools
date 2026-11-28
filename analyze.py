import csv, os, shutil, time
from datetime import datetime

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
mem_percent = (info["MemTotal"] - info["MemAvailable"]) / info["MemTotal"] * 100

total, used, free = shutil.disk_usage("/")
disk_percent = used / total * 100

cpu = cpu_percent()
now = datetime.now().strftime("%Y-%m-%d %H:%M")

path = os.path.expanduser("~/metrics.csv")
new_file = not os.path.exists(path)
with open(path, "a", newline="") as f:
    w = csv.writer(f)
    if new_file:
        w.writerow(["time", "cpu", "mem", "disk"])
    w.writerow([now, f"{cpu:.1f}", f"{mem_percent:.1f}", f"{disk_percent:.1f}"])

with open(path) as f:
    rows = list(csv.DictReader(f))

def stats(key):
    vals = [float(r[key]) for r in rows]
    return sum(vals) / len(vals), max(vals)

print(f"記録しました（全{len(rows)}件）")
for key, label in [("cpu", "CPU "), ("mem", "MEM "), ("disk", "DISK")]:
    avg, mx = stats(key)
    print(f"{label} 平均 {avg:5.1f}%  最大 {mx:5.1f}%")
