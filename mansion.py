n, w = map(int, input().strip().split())
l = []
for i in range(n):
    l.append(int(input()))

#answer = 0
currentsum = sum(l[0:w]) # leftmost range
for i in range(1, n-w+1):
    # instead of calculating the sum again
    #   i subtract one house and add one house instead
    newsum = currentsum - l[i-1] + l[i+w-1]
    answer = max(currentsum, newsum)
    currentsum = newsum
    # answer = max(answer, sum(l[i:i+w]))

print(answer)