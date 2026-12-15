from collections import Counter
class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        n = len(nums)
        con = n/2
        print("con =", con)
        c = Counter(nums)
        print(c)
        for k,v in c.items():
            if v > con:
                return k
            
            
            