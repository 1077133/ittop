a = open("server_a.txt", encoding="utf-8")
b = open("server_b.txt", encoding="utf-8")
o = open("timeline.txt", "w", encoding="utf-8")

x = a.readline()
y = b.readline()

while x != "" or y != "":
    if x == "":
        o.write(y)
        y = b.readline()
    elif y == "":
        o.write(x)
        x = a.readline()
    else:
        p = x.split("|")[0]
        q = y.split("|")[0]
        if p <= q:
            o.write(x)
            x = a.readline()
        else:
            o.write(y)
            y = b.readline()

a.close()
b.close()
o.close()
