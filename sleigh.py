n, s, k = map(int, input().strip().split())
cups = [i+1 for i in range(n)]
#print(cups)
for i in range(k):
    a, b = map(int, input().strip().split())
    cup = cups.pop(a - 1)
    cups.insert(b-1, cup)

print(cups.index(s)+1)
