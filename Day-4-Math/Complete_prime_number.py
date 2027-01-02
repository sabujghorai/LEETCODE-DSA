# Complete Palindrome or not 

# Check the number is complete palindrome or not
# meand prefix and suffix also should be also prime 
# Example 23 is prime here 2 and 3 is also true so true
# 19 is a prime number but in the suffix the 9 is not prime so false


def is_prime(num):
    if num <= 1:
        return False
    for i in range(2, num):
        if num % i == 0:
            return False

    return True


def complete_palindrome(num):
    if not is_prime(num):
        return False
    prefix = int(str(num)[0])
    suffix = int(str(num)[-1])
    if is_prime(prefix) and is_prime(suffix):
        return True
    return False


num = int(input("Enter Number: "))
print(complete_palindrome(num))