b = {}
with open("records.txt", encoding="utf-8") as f:
    for s in f:
        s = s.strip()
        if s == "":
            continue
        n, k = s.split("|")
        b[n] = int(k)

with open("attempts.txt", encoding="utf-8") as f:
    for s in f:
        s = s.strip()
        if s == "":
            continue
        n, k = s.split("|")
        k = int(k)
        if n not in b or k > b[n]:
            b[n] = k

t = sorted(b.items(), key=lambda x: (-x[1], x[0]))

with open("records.txt", "w", encoding="utf-8") as f:
    for n, k in t:
        f.write(n + "|" + str(k) + "\n")
