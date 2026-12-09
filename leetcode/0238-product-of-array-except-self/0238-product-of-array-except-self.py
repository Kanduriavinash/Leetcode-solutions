class Solution(object):
    def productExceptSelf(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        n=len(nums)
        res=[1]*n
        val=1
        for i in range(n):
            res[i]=val
            val=val*nums[i]
        val=1
        for j in range(n-1,-1,-1):
            res[j]=res[j]*val
            val=val*nums[j]
        return res
        