from collections import Counter

class Solution:
    def uniqueOccurrences(self, arr: list[int]) -> bool:
        a = Counter(arr)
        s = set()
        for char in a:
            s.add(a[char])
        return len(a) == len(s)