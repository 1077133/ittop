from datetime import datetime, date

s = input("Дата сдачи (ДД.ММ.ГГГГ): ")
try:
    d = datetime.strptime(s, "%d.%m.%Y").date()
except ValueError:
    print("Такой даты нет")
else:
    k = (d - date.today()).days
    if k > 0:
        print(f"До сдачи осталось дней: {k}")
    elif k < 0:
        print(f"Срок прошёл {abs(k)} дней назад")
    else:
        print("Сдача сегодня")
