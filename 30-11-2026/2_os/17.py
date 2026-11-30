from pathlib import Path

p = Path(input("Путь к папке: "))
if not p.is_dir():
    print("Путь не ведёт к папке")
else:
    d = {}
    for x in p.rglob("*"):
        if x.is_file():
            e = x.suffix.lower()
            if e == "":
                e = "без расширения"
            if e in d:
                d[e][0] += 1
                d[e][1] += x.stat().st_size
            else:
                d[e] = [1, x.stat().st_size]
    for e in sorted(d):
        print(e, "-", d[e][0], "файлов,", d[e][1], "байт")
