a = {}
with open("notes_old.txt", encoding="utf-8") as f:
    for s in f:
        s = s.rstrip("\n")
        if s.strip() == "":
            continue
        n, t = s.split("|", 1)
        a[int(n)] = t

b = {}
with open("notes_new.txt", encoding="utf-8") as f:
    for s in f:
        s = s.rstrip("\n")
        if s.strip() == "":
            continue
        n, t = s.split("|", 1)
        b[int(n)] = t

c = []
for n in a:
    if n in b and a[n] != b[n]:
        c.append(n)
c.sort()

with open("notes.txt", "w", encoding="utf-8") as f:
    for n in sorted(b):
        f.write(str(n) + "|" + b[n] + "\n")

with open("changed.txt", "w", encoding="utf-8") as f:
    for n in c:
        f.write(str(n) + "\n")
