class Solution(object):
    def romanToInt(self, s):
        """
        :type s: str
        :rtype: int
        """
        x={
            'I' : 1, 'V' : 5 , 'X' : 10,'L':50, 'C' : 100, 'D' : 500, 'M' : 1000
        }
        c=0
        for i in range(len(s)-1):
            if x[s[i]] < x[s[i+1]]:
                c-=x[s[i]]
            else:
                c+=x[s[i]]
        return c+x[s[-1]]


        