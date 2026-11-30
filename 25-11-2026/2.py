p = {}
with open("prices.txt", encoding="utf-8") as f:
    for s in f:
        s = s.strip()
        if s == "":
            continue
        n, c = s.split("|")
        p[n] = int(c)

b = []
with open("basket.txt", encoding="utf-8") as f:
    for s in f:
        s = s.strip()
        if s == "":
            continue
        n, c = s.split("|")
        b.append((n, int(c)))

o = []
d = {}
m = []

for n, c in b:
    if n not in p:
        if n not in m:
            m.append(n)
        continue
    if n not in d:
        d[n] = 0
        o.append(n)
    d[n] += c

t = 0
with open("receipt.txt", "w", encoding="utf-8") as f:
    for n in o:
        k = d[n] * p[n]
        t += k
        f.write(n + "|" + str(d[n]) + "|" + str(k) + "\n")
    f.write("Итого|" + str(t) + "\n")

with open("missing.txt", "w", encoding="utf-8") as f:
    for n in m:
        f.write(n + "\n")
