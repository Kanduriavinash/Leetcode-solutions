class Solution(object):
    def repeatedCharacter(self, s):
        """
        :type s: str
        :rtype: str
        """
        count={}
        for i in s:
            if i in count:
                count[i]+=1
                if count[i]==2:
                    return i
            else:
                count[i]=1
        

        