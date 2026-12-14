class Solution(object):
    def isPalindrome(self, s):
        """
        :type s: str
        :rtype: bool
        """
        
        s=s.lower()
        left=0
        right=len(s)-1
        while right>=left:
            if not s[left].isalnum():
                left+=1
            elif not s[right].isalnum():
                right-=1
            elif s[left]!=s[right]:
                return False
            else:
                left+=1
                right-=1
        return True
  