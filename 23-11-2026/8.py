p = float(input("Цена: "))
s = float(input("Скидка в процентах: "))
d = p * s / 100
print(f"Исходная цена: {p:.2f} руб.")
print(f"Скидка: {d:.2f} руб.")
print(f"Итоговая цена: {p - d:.2f} руб.")
