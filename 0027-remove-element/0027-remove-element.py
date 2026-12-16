class Solution:
    def removeElement(self, nums: list[int], val: int) -> int:
        record = 0

        for find in range(len(nums)):
            if nums[find] != val:
                nums[record] = nums[find]
                record += 1
                print(nums)

        return record