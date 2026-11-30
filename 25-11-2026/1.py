g = {}
with open("grades.txt", encoding="utf-8") as f:
    for s in f:
        s = s.strip()
        if s == "":
            continue
        n, m = s.split("|")
        if n in g:
            g[n].append(int(m))
        else:
            g[n] = [int(m)]

r = []
for n in g:
    a = sum(g[n]) / len(g[n])
    r.append((n, len(g[n]), a))

r.sort(key=lambda t: (-t[2], t[0]))

with open("report.txt", "w", encoding="utf-8") as f:
    for n, k, a in r:
        f.write(n + "|" + str(k) + "|" + format(a, ".2f") + "\n")
