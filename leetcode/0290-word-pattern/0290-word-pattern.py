class Solution(object):
    def wordPattern(self, pattern, s):
        """
        :type pattern: str
        :type s: str
        :rtype: bool
        """
        x=[]
        y=[]
        s=s.split()
        w=pattern.split()
        if len(s) != len(pattern):
            return False
        for i in range(len(s)):
            x.append(s.index(s[i]))
            y.append(pattern.index(pattern[i]))
        return x==y

        