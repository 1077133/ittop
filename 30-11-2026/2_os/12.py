from pathlib import Path

p = Path(input("Путь: "))
a = p.resolve()
print("Абсолютный путь:", a)
if not a.exists():
    print("Такого пути нет")
elif a.is_file():
    print("Это файл")
elif a.is_dir():
    print("Это папка")
else:
    print("Это другой объект")
