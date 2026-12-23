
x, y = map(int, input().split())
s = 0

for i in range(x, y + 1):
    if i % 2 == 0:
        s += i

print(s)