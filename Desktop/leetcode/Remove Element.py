class Solution:
    def removeElement(self, nums: list[int], val: int) -> int:
        for i in sorted(nums):
            if i==val:
                nums.remove(i)
        return len(nums)
