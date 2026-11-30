with open("article.txt", encoding="utf-8") as f:
    s = f.read().lower()

w = []
c = ""
for x in s:
    if x.isalpha():
        c += x
    elif c != "":
        w.append(c)
        c = ""
if c != "":
    w.append(c)

d = {}
for x in w:
    d[x] = d.get(x, 0) + 1

t = sorted(d.items(), key=lambda x: (-x[1], x[0]))[:5]

with open("top_words.txt", "w", encoding="utf-8") as f:
    for x, k in t:
        f.write(x + "|" + str(k) + "\n")
