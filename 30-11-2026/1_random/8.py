import random

n = int(input("Сколько наборов: "))
a = 0
b = 0
c = 0
for i in range(n):
    x = random.randint(1, 100)
    if x <= 70:
        a += 1
    elif x <= 95:
        b += 1
    else:
        c += 1

print("Обычных:", a)
print("Редких:", b)
print("Легендарных:", c)
