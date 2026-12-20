roman = {
    1000: "M",
    500: "D",
    100: "C",
    50: "L",
    10: "X",
    5: "V",
    4: "IV",
    1: "I"
}

nums = int(input("Enter a number :"))
result = ""
for value, symbol in roman.items():
    while nums >= value:
        result += symbol
        nums -= value

print(result)