def count_freq(s):
    d = {}
    for i in s:
        d[i] = d.get(i, 0) + 1
    return d

print(count_freq("hello world"))