class Solution(object):
    def findMissingElements(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        seen=range(min(nums)+1,max(nums))
        for i in nums:
            if i in seen:
                seen.remove(i)
        return seen
        

        