from pathlib import Path

p = Path(input("Путь к папке: "))
k = int(input("Сколько файлов показать: "))

if not p.is_dir():
    print("Путь не ведёт к папке")
else:
    a = []
    for x in p.iterdir():
        if x.is_file():
            a.append((x.name, x.stat().st_size))
    a.sort(key=lambda t: (-t[1], t[0]))
    for i in range(min(k, len(a))):
        print(a[i][0], "-", a[i][1], "байт")
