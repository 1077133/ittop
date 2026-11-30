import random

s = input("Имена через запятую: ")
seed = int(input("seed: "))
a = []
for x in s.split(","):
    x = x.strip()
    if x != "":
        a.append(x)

r = random.Random(seed)
r.shuffle(a)
print("Порядок:", a)

i = 0
while i + 1 < len(a):
    x = a[i]
    y = a[i + 1]
    if r.randint(0, 1) == 0:
        w = x
    else:
        w = y
    print(f"{x} - {y}: победил {w}")
    i += 2

if len(a) % 2 == 1:
    print(f"{a[-1]} проходит дальше без игры")
