class Solution:
    def findDisappearedNumbers(self, nums: list[int]) -> list[int]:
        sp = []
        for i in range(1, len(nums) + 1):
            if i in nums:
                continue
            else:
                sp.append(i)
        return sp
