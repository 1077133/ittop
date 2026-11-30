d = {}
e = []

with open("requests.txt", encoding="utf-8") as f:
    l = f.readlines()

for i in range(len(l)):
    s = l[i].strip()
    if s == "":
        continue
    p = s.split("|", 2)
    x = int(p[1])
    if p[0] == "OPEN":
        if x in d:
            e.append(str(i + 1) + "|" + s)
        else:
            d[x] = p[2]
    else:
        if x in d:
            del d[x]
        else:
            e.append(str(i + 1) + "|" + s)

with open("pending.txt", "w", encoding="utf-8") as f:
    for x in sorted(d):
        f.write(str(x) + "|" + d[x] + "\n")

with open("errors.txt", "w", encoding="utf-8") as f:
    for s in e:
        f.write(s + "\n")
