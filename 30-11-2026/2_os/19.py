from pathlib import Path

p = Path(input("Путь к папке: "))
if not p.is_dir():
    print("Путь не ведёт к папке")
else:
    for x in list(p.iterdir()):
        if x.is_file():
            e = x.suffix.lower()
            if e == "":
                f = "no_extension"
            else:
                f = e[1:]
            t = p / f
            t.mkdir(exist_ok=True)
            g = t / x.name
            i = 1
            while g.exists():
                g = t / (x.stem + "_" + str(i) + x.suffix)
                i += 1
            x.rename(g)
            print(x.name, "->", g)
