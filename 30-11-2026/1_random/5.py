import random

v = ["камень", "ножницы", "бумага"]
p = 0
c = 0
r = 0
while r < 5:
    u = input("Твой ход: ").strip().lower()
    if u not in v:
        print("Некорректный ввод, попробуй ещё раз")
        continue
    k = random.choice(v)
    print("Ты:", u, "| Компьютер:", k)
    if u == k:
        print("Ничья")
    elif (u == "камень" and k == "ножницы") or (u == "ножницы" and k == "бумага") or (u == "бумага" and k == "камень"):
        print("Ты победил в раунде")
        p += 1
    else:
        print("Компьютер победил в раунде")
        c += 1
    r += 1

print(f"Итог: ты {p} : {c} компьютер")
