from pathlib import Path

p = Path(input("Путь к папке: "))
e = input("Расширение: ").strip().lower()
if e != "" and e[0] != ".":
    e = "." + e

if not p.is_dir():
    print("Путь не ведёт к папке")
else:
    a = []
    for x in p.iterdir():
        if x.is_file() and x.suffix.lower() == e:
            a.append(x.name)
    a.sort()
    for x in a:
        print(x)
    print("Найдено файлов:", len(a))
