import random

n = int(input("Число раундов: "))
d = {}
for s in range(2, 13):
    d[s] = 0

for i in range(n):
    s = random.randint(1, 6) + random.randint(1, 6)
    d[s] += 1

for s in range(2, 13):
    print(s, "-", d[s])

m = max(d.values())
a = []
for s in range(2, 13):
    if d[s] == m:
        a.append(s)
print("Чаще всего:", a, "- попадалось в", m, "раундах")
