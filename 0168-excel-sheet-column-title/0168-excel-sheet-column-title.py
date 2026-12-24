class Solution:
    def convertToTitle(self, columnNumber: int) -> str:
        result = ""

        while columnNumber > 0:
            columnNumber -= 1

            remainder = columnNumber % 26

            character = chr(ord('A') + remainder)

            result += character

            columnNumber //= 26

        return result[::-1]
