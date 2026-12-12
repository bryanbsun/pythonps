n = int(input())
days = input()

answer = 0
for stop in range(n+1):
    skill = 1
    money = 0
    for i in range(n):
        day = days[i]
        if day == "C":
            if i < stop:
                skill += 1
            else: #paint
                money += skill
        else: # == "M"
            money += skill
    answer = max(answer, money)

print(answer)