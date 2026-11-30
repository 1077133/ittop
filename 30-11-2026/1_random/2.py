import random

s = input("Имена через запятую: ")
a = []
for x in s.split(","):
    x = x.strip()
    if x != "":
        a.append(x)

if len(a) == 0:
    print("Список пуст, выбирать некого")
else:
    print("Выбран:", random.choice(a))
