import random
import time

input("Нажми Enter, чтобы начать")
time.sleep(random.uniform(2, 5))
print("Жми Enter!")
t = time.perf_counter()
input()
e = time.perf_counter()
print(f"Твоя реакция: {round((e - t) * 1000)} мс")
