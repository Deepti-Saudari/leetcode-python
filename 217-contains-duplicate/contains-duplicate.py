class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        temp=set(nums)
        return not len(nums)==len(temp)
        