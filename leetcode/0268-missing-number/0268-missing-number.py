class Solution(object):
    def missingNumber(self, nums):
        lar=len(nums)
        x=lar
        for i in range(lar):
            if x in nums:
                x-=1
            else:
                return x
        return 0
        