class Solution(object):
    def findDuplicates(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        seen=set()
        temp=set()
        for num in nums:
            if num in seen: 
                temp.add(num)
            seen.add(num)
        x=[]
        for i in temp:
            x.append(i)
        return x