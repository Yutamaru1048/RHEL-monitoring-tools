import csv, os, json, urllib.request

path = os.path.expanduser("~/metrics.csv")
with open(path) as f:
    rows = list(csv.DictReader(f))

def stats(key):
    vals = [float(r[key]) for r in rows]
    return sum(vals) / len(vals), max(vals)

lines = [f"稼働データ集計（全{len(rows)}件）", "```"]
for key, label in [("cpu", "CPU "), ("mem", "MEM "), ("disk", "DISK")]:
    avg, mx = stats(key)
    lines.append(f"{label} 平均 {avg:5.1f}%  最大 {mx:5.1f}%")
lines.append("```")
message = "\n".join(lines)
print(message)

url = os.environ["SLACK_WEBHOOK_URL"]
data = json.dumps({"text": message}).encode()
req = urllib.request.Request(url, data=data, headers={"Content-Type": "application/json"})
print(urllib.request.urlopen(req).read().decode())
