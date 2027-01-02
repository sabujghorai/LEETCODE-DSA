# Complete Palindrome or not 

# Check the number is complete palindrome or not
# meand prefix and suffix also should be also prime 
# Example 23 is prime here 2 and 3 is also true so true
# 19 is a prime number but in the suffix the 9 is not prime so false


def is_prime(num):
    if num <= 1:
        return "Not Prime"

    for i in range(2,num):
        if num % i == 0:
            return "Not Prime"
    return "Prime"

num = int(input("Enter Number :"))
print(is_prime(num))
    