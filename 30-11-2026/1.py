import random

a = int(input("Введи количество бросков: "))
s = 0

for i in range(1, a + 1):
    n = random.randint(1, 6)
    print(f"Бросок {i}: {n}")
    s += n
print(f"Сумма всех бросоков: {s}")