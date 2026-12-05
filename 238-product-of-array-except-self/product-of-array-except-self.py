class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        product=1
        res=[]
        temp=0
        for i in range(len(nums)):
            if nums[i]!=0:
                product*=nums[i] 
            else:
                temp+=1
        if temp==1:
            res=[0 if i!=0 else int(product) for i in nums]
        elif temp>=2:
            return [0]*len(nums)
        else:
            res=[int(product/i) for i in nums if i!=0]
        return res
            

        