# 172. Factorial Trailing Zeroes
# Means if the factorial of the number ends with 0 print true else false

def factorial(n):
    count = 0

    while n >= 5:
        n //= 5
        count += n
    return count

n = int(input("Enter Number :"))
print(f"Zeros : {(factorial(n))}")