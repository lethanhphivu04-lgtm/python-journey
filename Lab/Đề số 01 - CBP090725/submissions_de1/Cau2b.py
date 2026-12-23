
s = input()
x, y = map(int, input().split())

dem = 0
for i in s[x-1:y]:
    if i.isdigit():
        dem += 1

print(dem)