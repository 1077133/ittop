from pathlib import Path

p = Path(input("Путь: "))
print("Имя файла:", p.name)
print("Имя без расширения:", p.stem)
print("Расширение:", p.suffix)
print("Родительская папка:", p.parent)
