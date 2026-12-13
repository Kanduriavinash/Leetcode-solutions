class Solution(object):
    def maxProduct(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        curr=prev=glob_sum=nums[0]
        for i in range(1,len(nums)):
            n=nums[i]
            candidates=(n,prev*n,curr*n)
            curr=max(candidates)
            prev=min(candidates)
            glob_sum=max(curr,glob_sum)

        return glob_sum