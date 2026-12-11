class Solution(object):
    def firstMissingPositive(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        nums.sort()
        target=1
        for num in nums:
            if num == target:
                target+=1
            elif num > target:
                return target
        return target



        