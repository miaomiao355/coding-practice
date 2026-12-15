from collections import Counter

class Solution:
    def firstUniqChar(self, s: str) -> int:
        d = Counter(s)

        for i, char in enumerate(s):
            if d[char] == 1:
                print(i, d[char])
                return i
        return -1



            
            
        

        