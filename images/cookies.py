D, c0 = map(int, input().strip().split())
p1, c1 = map(int, input().strip().split())
p2, c2 = map(int, input().strip().split())

answer = 0

# assume we don't buy any factory even if we can
cookies = 0
rate = c0
for i in range(D):
    cookies += rate
answer = cookies

# assume we buy factory 1 when we can
cookies = 0
rate = c0
bought1 = False
for i in range(D):
    cookies += rate
    if cookies >= p1 and not bought1:
        print(f'Bought factory 1 on Day {i+1}')
        cookies -= p1
        rate += c1
        bought1 = True
answer = max(answer, cookies)

# assume we buy factory 2 when we can
cookies = 0
rate = c0
bought2 = False
for i in range(D):
    cookies += rate
    if cookies >= p2 and not bought2:
        print(f'Bought factory 2 on Day {i+1}')
        cookies -= p2
        rate += c2
        bought2 = True
answer = max(answer, cookies)

# assume we buy both, in the order 1 -> 2
cookies = 0
rate = c0
bought1 = False
bought2 = False
for i in range(D):
    cookies += rate
    if cookies >= p1 and not bought1:
        print(f'Bought factory 1 on Day {i+1}')
        cookies -= p1
        rate += c1
        bought1 = True
    if cookies >= p2 and not bought2:
        print(f'Bought factory 2 on Day {i+1}')
        cookies -= p2
        rate += c2
        bought2 = True
answer = max(answer, cookies)

# assume we buy both, in the order 2 -> 1
cookies = 0
rate = c0
bought1 = False
bought2 = False
for i in range(D):
    cookies += rate
    if cookies >= p2 and not bought2:
        print(f'Bought factory 2 on Day {i+1}')
        cookies -= p2
        rate += c2
        bought2 = True
    if cookies >= p1 and not bought1:
        print(f'Bought factory 1 on Day {i+1}')
        cookies -= p1
        rate += c1
        bought1 = True
answer = max(answer, cookies)

print(answer)
