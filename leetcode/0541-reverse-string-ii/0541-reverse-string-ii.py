class Solution(object):
    def reverseStr(self, s, k):
        """
        :type s: str
        :type k: int
        :rtype: str
        """
        s=list(s)
        step=2*k
        for i in range(0,len(s),step):
            rev=s[i:i+k]
            s[i:i+k]=rev[::-1]

        return "".join(s)