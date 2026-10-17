# 
# Python Problem Solver
# Week 16 Problem 1: Codec 
#

DIGITS = "0123456789ABCDEF"

def to_hex(n):
    if n == 0:
        return "0x0"
    s = ""
    while n > 0:
        s = DIGITS[n % 16] + s   # remainder gives the next digit (right to left)
        n //= 16
    return "0x" + s

def to_dec(h):
    n = 0
    for ch in h[2:].upper():     # skip the "0x" prefix
        n = n * 16 + DIGITS.index(ch)
    return n

s = input().strip()
if s.lower().startswith("0x"):
    print(to_dec(s))
else:
    print(to_hex(int(s)))
