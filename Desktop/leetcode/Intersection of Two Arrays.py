class Solution:
    def intersection(self, nums1: list[int], nums2: list[int]) -> list[int]:
        res=set(nums1)
        res1=set(nums2)
        list1=list(res & res1)
        return list1
