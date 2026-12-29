import json, re, sys
names = []
for line in sys.stdin:
    if line.startswith("+") and "filename=" in line:
        m = re.search(r'filename="?([^"\s;]+)', line)
        if m:
            names.append(m.group(1))
print(json.dumps({"attachments": names}, separators=(",", ":")))