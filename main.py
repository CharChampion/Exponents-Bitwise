a = int(input("Enter a number: "))

def powertwo(n):
    while n > 1:
        if n & 1:
            return False
        n >>= 1
    return True

print(powertwo(a))