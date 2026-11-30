from pathlib import Path

p = Path(input("Имя папки проекта: "))
for x in ["src", "data/raw", "data/processed"]:
    f = p / x
    f.mkdir(parents=True, exist_ok=True)
    print(f.resolve())
