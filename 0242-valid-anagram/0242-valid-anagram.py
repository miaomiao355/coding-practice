class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        d = {}
        e = {}

        for char in s:
            if char in d:
                d[char] += 1
            else:
                d[char] = 1
        for char in t:
            if char in e:
                e[char] += 1
            else:
                e[char] = 1
 
        if d == e:
            return True
        else:
            return False