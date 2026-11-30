import time

n = int(input("n: "))

a = []
s1 = 0
for j in range(5):
    t = time.perf_counter()
    s1 = 0
    for i in range(1, n + 1):
        s1 += i
    a.append(time.perf_counter() - t)

b = []
s2 = 0
for j in range(5):
    t = time.perf_counter()
    s2 = sum(range(1, n + 1))
    b.append(time.perf_counter() - t)

a.sort()
b.sort()
print(f"Цикл: {a[2] * 1000:.3f} мс")
print(f"sum(range): {b[2] * 1000:.3f} мс")
print("Суммы совпали:", s1 == s2)
