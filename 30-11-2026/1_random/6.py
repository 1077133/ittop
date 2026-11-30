import random

n = random.randint(1, 100)
for i in range(1, 8):
    x = int(input(f"Попытка {i}, твоё число: "))
    if x == n:
        print(f"Угадал с попытки {i}!")
        break
    elif x < n:
        print("Загаданное число больше")
    else:
        print("Загаданное число меньше")
else:
    print("Попытки кончились, было загадано:", n)
