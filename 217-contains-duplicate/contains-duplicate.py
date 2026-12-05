class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        seen=set()
        for i in nums:
            if i in seen:
                seen.remove(i)
            seen.add(i)
        return not len(seen)==len(nums)
        