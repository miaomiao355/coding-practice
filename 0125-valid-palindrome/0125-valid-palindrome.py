class Solution:
    def isPalindrome(self, s: str) -> bool:
        s = s.lower().strip()
        result = ""

        for char in s:
            if char.isalnum() is True:
                result += char

        print(result)
        terbalik = result[::-1]
        return result == terbalik
        

