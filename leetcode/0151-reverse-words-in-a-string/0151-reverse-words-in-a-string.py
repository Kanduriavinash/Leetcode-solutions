class Solution(object):
    def reverseWords(self, s):
        """
        :type s: str
        :rtype: str
        """
        x=[]
        x=s.split()
        y=[]
        for i in range(len(x)-1,-1,-1):
            if i==0:
                y.append(x[i])
            else:
                y.append(x[i])
                y.append(' ')
        return "".join(y)

            

    
        