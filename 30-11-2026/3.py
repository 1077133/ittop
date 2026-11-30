import random

n = int(input())
m = [input() for _ in range(n)]

random.shuffle(m)

for i,a in enumerate(m, start=1):
    print(f"{i}: {a}")