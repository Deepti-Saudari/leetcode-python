class Solution(object):
    def findMissingElements(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        # if not nums:
        #     return []
        seen=range(min(nums),max(nums))
        for i in nums:
            if i in seen:
                seen.remove(i)
        return seen
        

        