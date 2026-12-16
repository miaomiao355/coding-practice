class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        record = 1

        for find in range(1, len(nums)):
            if nums[find - 1] != nums[find]:
                nums[record] = nums[find]
                record += 1
        
        nums = nums[:record]
        return record

