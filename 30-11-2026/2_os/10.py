from pathlib import Path

a = Path(input("Первая папка: "))
b = Path(input("Вторая папка: "))

d1 = {}
for x in a.rglob("*"):
    if x.is_file():
        d1[str(x.relative_to(a))] = x.stat().st_size

d2 = {}
for x in b.rglob("*"):
    if x.is_file():
        d2[str(x.relative_to(b))] = x.stat().st_size

o1 = []
for k in d1:
    if k not in d2:
        o1.append(k)

o2 = []
for k in d2:
    if k not in d1:
        o2.append(k)

o3 = []
for k in d1:
    if k in d2 and d1[k] != d2[k]:
        o3.append(k)

o1.sort()
o2.sort()
o3.sort()
print("Только в первой:", o1)
print("Только во второй:", o2)
print("Разный размер:", o3)
