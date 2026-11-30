import random


def flip(m):
    o = 0
    r = 0
    for i in range(m):
        if random.randint(0, 1) == 0:
            o += 1
        else:
            r += 1
    print(f"Бросков: {m}, орлов: {o}, решек: {r}")
    print(f"Орлы: {o / m * 100:.1f}%, решки: {r / m * 100:.1f}%")


n = int(input("Число бросков: "))
flip(n)
flip(10)
flip(1000)
