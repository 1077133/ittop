import time

n = int(input("Сколько секунд: "))
for i in range(n, 0, -1):
    print(i)
    time.sleep(1)
print("Время вышло!")
