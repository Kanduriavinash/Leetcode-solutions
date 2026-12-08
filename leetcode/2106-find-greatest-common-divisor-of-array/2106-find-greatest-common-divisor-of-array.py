class Solution(object):
    def findGCD(self, nums):
        a=min(nums)
        b=max(nums)
        while a !=0:
            a,b=b%a,a
        return b