from datetime import datetime

s = input("Дата (ДД.ММ.ГГГГ): ")
w = ["понедельник", "вторник", "среда", "четверг", "пятница", "суббота", "воскресенье"]
try:
    d = datetime.strptime(s, "%d.%m.%Y")
except ValueError:
    print("Такой даты нет")
else:
    print(w[d.weekday()])
