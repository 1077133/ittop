from datetime import datetime, timedelta

s = input("Дата первого занятия (ДД.ММ.ГГГГ): ")
n = int(input("Количество занятий: "))
try:
    d = datetime.strptime(s, "%d.%m.%Y")
except ValueError:
    print("Такой даты нет")
else:
    for i in range(n):
        print(i + 1, "-", d.strftime("%d.%m.%Y"))
        d += timedelta(days=7)
