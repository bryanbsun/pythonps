a, b, c = map(int, input().strip().split())

s = a + max(b,c) + 1
d = s - a - b
e = 1
f = s - c - e
g = s - a - c
h = s - b - e
i = s - d - f

print(a,b,d)
print(c,e,f)
print(g,h,i)