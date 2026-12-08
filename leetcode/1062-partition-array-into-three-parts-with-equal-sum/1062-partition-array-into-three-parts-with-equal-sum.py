class Solution(object):
    def canThreePartsEqualSum(self, arr):
        total=sum(arr)
        if total % 3 != 0:
            return False
        part=total/3
        left=[]
        right=[]
        mid=[]
        for i in range(1, len(arr)-1):
            left=arr[:i]
            if sum(left)==part:
                for j in range(i+1,len(arr)):
                    mid=arr[i:j]
                    right=arr[j:]
                    if sum(mid)==part and sum(right)==part:
                        return True
        return False

        