import random

a = input("Введи имена через запятую: ")
n = [name.strip() for name in a.split(",") if name.strip()]

if n:
    m = random.choice(n)
    print(f"Выбранный участник: {m}")
else:
    print("Список пуст")