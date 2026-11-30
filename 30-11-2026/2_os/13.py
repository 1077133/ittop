from pathlib import Path

p = Path(input("Путь к папке: "))
if not p.is_dir():
    print("Путь не ведёт к папке")
else:
    a = []
    b = []
    for x in p.iterdir():
        if x.is_dir():
            a.append(x.name)
        elif x.is_file():
            b.append(x.name)
    a.sort()
    b.sort()
    print("Папки:", a)
    print("Файлы:", b)
