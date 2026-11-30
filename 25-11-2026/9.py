s = {}
with open("stock.txt", encoding="utf-8") as f:
    for x in f:
        x = x.strip()
        if x == "":
            continue
        n, k = x.split("|")
        s[n] = int(k)

r = []

with open("operations.txt", encoding="utf-8") as f:
    l = f.readlines()

for i in range(len(l)):
    x = l[i].strip()
    if x == "":
        continue
    p = x.split("|")
    if (len(p) != 3 or p[0] not in ("IN", "OUT")
            or p[1] == "" or not p[2].isdigit()
            or int(p[2]) <= 0):
        r.append(str(i + 1) + "|FORMAT")
        continue
    c = p[0]
    n = p[1]
    k = int(p[2])
    if n not in s:
        s[n] = 0
    if c == "IN":
        s[n] += k
    else:
        if s[n] < k:
            r.append(str(i + 1) + "|" + n + "|" + str(k) + "|" + str(s[n]))
        else:
            s[n] -= k

with open("stock_final.txt", "w", encoding="utf-8") as f:
    for n in sorted(s):
        if s[n] > 0:
            f.write(n + "|" + str(s[n]) + "\n")

with open("rejected.txt", "w", encoding="utf-8") as f:
    for x in r:
        f.write(x + "\n")
