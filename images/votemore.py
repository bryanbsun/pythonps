N = int(input().strip())
votes = input().strip()

d = {}
for c in votes:
    if d.get(c):
        d[c] += 1
    else:
        d[c] = 1

maxc = max(d.values())
if list(d.values()).count(maxc) > 1:
    answer = "T"
else:
    answer = next((k for k, v in d.items() if v == maxc), None)

print(answer)
