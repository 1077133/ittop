import random

n = int(input("Сколько вопросов: "))
a = []
for i in range(n):
    a.append(input("Вопрос: "))

random.shuffle(a)

for i in range(n):
    print(f"{i + 1}. {a[i]}")
