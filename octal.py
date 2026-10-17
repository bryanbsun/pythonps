h = input("Input an hexadecimal number: ").upper()
n = 0
for d in h:
    if d.isdigit():
        n = n * 16 + int(d)
    else:
        n = n * 16 + ord(d) - 55
print(n)
