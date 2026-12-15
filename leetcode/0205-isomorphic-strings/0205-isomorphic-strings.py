class Solution(object):
    def isIsomorphic(self, s, t):
        x=[]
        y=[]
        for i in s:
            x.append(s.index(i))
        for i in t:
            y.append(t.index(i))
        if x==y:
            return True
        return False
  





















  # Time Complexity : O(n)
class Solution(object):
    def isIsomorphic(self, s, t):
        map1 = []
        map2 = []
        for idx in s:
            map1.append(s.index(idx))
        for idx in t:
            map2.append(t.index(idx))
        if map1 == map2:
            return True
        return False