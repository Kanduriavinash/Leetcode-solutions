class Solution(object):
    def missingNumber(self, nums):
        lar=len(nums)
        x=sum(nums)
        y=lar*(lar+1)//2
        return y-x
        