# 
# Python Problem Solver
# Week 15 Problem 2: Lantern Street
#

n = int(input())
b = list(map(int, input().strip().split())

best = 0
i = 0
while i < n:
    j = i
    while j < n and b[j] == b[i]:
        j += 1
    best = max(best, (j - i) * b[i])
    i = j

print(best)


