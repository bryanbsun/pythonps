# 
# Python Problem Solver
# Week 15 Example 1: Level Ground (2022 AIO P2) 
#

N = 0
A = []
answer = 0

# Read the value of N.
N = int(input().strip())

# Read the altitudes.
A = list(map(int, input().strip().split()))

lastalt = 0
intensity = 0

for alt in A:
    if alt  == lastalt:
        intensity += alt
    else: 
        intensity = alt
    answer = max(answer, intensity)
    lastalt = alt 

# Write the answer.
print(answer)
