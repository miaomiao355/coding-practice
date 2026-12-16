class Solution:
    def sortedSquares(self, nums: list[int]) -> list[int]:
        result = []
        for num in nums:
            num = num ** 2
            result.append(num)
        result.sort()
        return result

