class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        r = {}
        m = {}

        for char in ransomNote:
            if char in r:
                r[char] += 1
            else:
                r[char] = 1
        for char in magazine:
            if char in m:
                m[char] += 1
            else:
                m[char] = 1
        
        for char in r:
            print(char, r[char], m.get(char, 0))

            if m.get(char, 0) < r[char]:
                return False

        return True