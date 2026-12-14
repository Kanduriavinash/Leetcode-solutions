class Solution(object):
    def isAnagram(self, s, t):
        """
        :type s: str
        :type t: str
        :rtype: bool
        """
        if len(s) != len(t):
            return False
        k=[]
        for i in s:
            k.append(i)
        for i in t:
            if i not in k:
                return False
            else:
                k.remove(i)
        return True
        