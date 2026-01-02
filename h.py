a = input("Enter binary number: ")
if set(a) <= {'0', '1'}:
    b = 0
    n = int(a)
    while n > 0:
        b = b * 10 + n % 10
        n //= 10
    print("Reversed binary:", b)
else:
    print("Not a binary number")