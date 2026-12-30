# 172. Factorial Trailing Zeroes
# Means if the factorial of the number ends with 0 print true else false

def factorial(n):
    if n == 0:
        return 1
    return n * factorial(n-1)


n = int(input("Enter Number :"))
print(f"Factorial is : {(factorial(n))}")

if str(factorial(n)).endswith("0"):
    print(True)
else:
    print(False)