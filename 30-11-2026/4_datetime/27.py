from datetime import datetime, timedelta

s = input("Дата начала (ДД.ММ.ГГГГ): ")
a = input("Время начала (ЧЧ:ММ): ")
b = input("Время конца (ЧЧ:ММ): ")
try:
    d = datetime.strptime(s, "%d.%m.%Y").date()
    t1 = datetime.strptime(a, "%H:%M").time()
    t2 = datetime.strptime(b, "%H:%M").time()
except ValueError:
    print("Неверно введена дата или время")
else:
    st = datetime.combine(d, t1)
    en = datetime.combine(d, t2)
    if en < st:
        en += timedelta(days=1)
    m = int((en - st).total_seconds() // 60)
    print("Смена закончилась:", en.strftime("%d.%m.%Y"), en.strftime("%H:%M"))
    print(f"Длительность: {m // 60} ч {m % 60} мин")
