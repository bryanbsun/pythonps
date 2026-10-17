n = 100
l = list(range(n+1))

for i in range(2, n):
    if l[i]:
        for j in range(i*2, n+1, i):
            l[j] = 0

for i in range(2, n+1):
    if l[i]:
        print(l[i], end = " ")
print()


