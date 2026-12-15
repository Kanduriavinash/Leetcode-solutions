class Solution(object):
    def mergeAlternately(self, word1, word2):
        """
        :type word1: str
        :type word2: str
        :rtype: str
        """
        x=word1
        y=word2
        z=[]
        xlen=len(word1)
        ylen=len(word2)
        r=min(xlen,ylen)
        for i in range(r):
            z.append(x[i])
            z.append(y[i])
        if len(word1)==r:
            z.append(word2[r:])
        else:
            z.append(word1[r:])

        return "".join(z)

        