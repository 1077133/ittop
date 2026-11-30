import random

n = int(input("Число бросков: "))
s = 0
for i in range(n):
    k = random.randint(1, 6)
    print(k)
    s += k
print("Сумма:", s)
