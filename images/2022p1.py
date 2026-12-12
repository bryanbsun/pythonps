import sys
sys.setrecursionlimit(1000000000)

#
# Solution Template for Election II
# 
# Australian Informatics Olympiad 2022
# 
# This file is provided to assist with reading of input and writing of output 
# for the problem. You may modify this file however you wish, or
# you may choose not to use this file at all.
#

# N is the number of votes.
N = 0

# votes contains the sequence of votes.
votes = ""

answer = None

# Read the value of N and the votes.
N = int(input().strip())
votes = input().strip()
counta, countb, countc = 0, 0, 0

# TODO: This is where you should compute your solution. Store the winning
# candidate ('A', 'B' or 'C'), or 'T' if there is a tie, into the variable
# answer.
counta = votes.count("A")
countb = votes.count("B")
countc = votes.count("C")

"""for c in votes:
    if c == "A":
        counta += 1
    elif c == "B":
        countb += 1
    elif c == "C":
        countc += 1
"""

maxc = max(counta, countb, countc)
if [counta, countb, countc].count(maxc) > 1:
    answer = "T"
elif counta == maxc:
    answer = "A"
elif countb == maxc:
    answer = "B"
elif countc == maxc:
    answer = "C"

"""
if counta > countb and counta > countc:
    answer = "A"
elif countb > countc and countb > counta:
    answer = "B"
elif countc > counta and countc > countb:
    answer = "C"
else:
    answer = "T"
"""

# Write the answer.
print(answer)