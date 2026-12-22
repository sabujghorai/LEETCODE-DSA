def is_palindrome(number):
    original = number
    reverse = 0

    while original > 0:
        remainder = original % 10
        reverse = reverse * 10 + remainder
        original = original // 10

    if reverse == number:
        return "Is palindrome"

    else:
        return "Is not a plindrome"

print(is_palindrome(12321))