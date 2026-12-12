N = int(input())
dishes = []
for i in range(N):
    dishes.append(int(input()))

answer = 1
lasteaten = dishes[0]
eaten = 0

for d in dishes[1:N]:
    eaten += d
    if eaten > lasteaten:
        answer += 1
        lasteaten = eaten
        eaten = 0

print(answer)
