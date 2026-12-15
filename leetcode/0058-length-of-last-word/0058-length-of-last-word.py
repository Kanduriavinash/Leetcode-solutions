class Solution(object):
    def lengthOfLastWord(self, s):
        """
        :type s: str
        :rtype: int
        """
        words=[]
        words=s.split()
        return len(words[-1])
        