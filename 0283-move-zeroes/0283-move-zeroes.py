class Solution:
    def moveZeroes(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        record = 0

        for find in range(len(nums)):
            if nums[find] != 0:
                nums[record], nums[find] = nums[find], nums[record]
                record += 1