class Solution:
    def runningSum(self, nums: list[int]) -> list[int]:
        i = 0
  
        for num in range(len(nums)-1):
            nums[i+1] = nums[i] + nums[i+1]
            i+=1
            
        return nums