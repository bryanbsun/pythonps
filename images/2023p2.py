import sys
sys.setrecursionlimit(1000000000)

#
# Solution Template for Distincto's Raffle
# 
# Australian Informatics Olympiad 2023
# 
# This file is provided to assist with reading of input and writing of output 
# for the problem. You may modify this file however you wish, or
# you may choose not to use this file at all.
#

# N is the number of competitors.
N = 0

# Competitors all submit a number between 1 and K inclusive.
K = 0

# numbers contains the submitted numbers.
numbers = []

# Read the values of N, K and the submitted numbers.
N, K = map(int, input().strip().split())
numbers = list(map(int, input().strip().split()))

# TODO: This is where you should compute your solution. Store the winning
# number, or -1 if there is no winning number, into the variable answer.
answer = -1
counts = [0] * (K+1)
for n in numbers:
    counts[n] += 1

#for i in range(1, K+1):
#    if counts[i] == 1:
#        answer = i

for c in counts:
    if c == 1:
        answer = counts.index(c)

#if answer == 0:
#    answer = -1
# Write the answer.
print(answer)