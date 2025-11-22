class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        for i in range(1,len(nums)):
            c=nums[i]
            y=nums[i-1]
            if c+y==target:
                return i-1,i
            else:
                continue
