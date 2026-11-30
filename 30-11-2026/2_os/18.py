from pathlib import Path


def show(p, lv, d):
    a = []
    b = []
    for x in p.iterdir():
        if x.is_dir():
            a.append(x)
        elif x.is_file():
            b.append(x)
    a.sort(key=lambda t: t.name)
    b.sort(key=lambda t: t.name)
    for x in a:
        print("  " * (lv + 1) + x.name)
        if lv + 1 < d:
            show(x, lv + 1, d)
    for x in b:
        print("  " * (lv + 1) + x.name)


p = Path(input("Корневая папка: "))
d = int(input("Максимальная глубина: "))
if not p.is_dir():
    print("Путь не ведёт к папке")
else:
    print(p.name)
    if d > 0:
        show(p, 0, d)
