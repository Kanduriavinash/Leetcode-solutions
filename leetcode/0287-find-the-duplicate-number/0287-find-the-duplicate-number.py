class Solution(object):
    def findDuplicate(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        ori=set()
        for num in nums:
            if num in ori: return num
            ori.add(num)

        