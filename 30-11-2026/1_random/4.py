import random

n = int(input("n: "))
k = int(input("k: "))
a = random.sample(range(1, n + 1), k)
a.sort()
print(*a)
