p = {}
with open("matches.txt", encoding="utf-8") as f:
    for s in f:
        s = s.strip()
        if s == "":
            continue
        a, b, r = s.split("|")
        for n in (a, b):
            if n not in p:
                p[n] = [0, 0, 0]
        p[a][0] += 1
        p[b][0] += 1
        if r == "X":
            p[a][1] += 1
            p[a][2] += 3
        elif r == "O":
            p[b][1] += 1
            p[b][2] += 3
        else:
            p[a][2] += 1
            p[b][2] += 1

t = []
for n in p:
    g, w, k = p[n]
    t.append((n, g, w, k))

t.sort(key=lambda x: (-x[3], -x[2], x[0]))

with open("leaders.txt", "w", encoding="utf-8") as f:
    for n, g, w, k in t:
        f.write(n + "|" + str(g) + "|" + str(w) + "|" + str(k) + "\n")
