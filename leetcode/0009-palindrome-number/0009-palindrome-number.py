class Solution(object):
    def isPalindrome(self, x):
        res=0
        y=x
        while x>0:
            last=x%10
            res=res*10 + last
            x=x//10
        return y==res