class Solution(object):
    def runningSum(self, nums):
        res=[]
        count=0
        for i in range(len(nums)):
            count=nums[i]+count
            res.append(count)
        return res
        