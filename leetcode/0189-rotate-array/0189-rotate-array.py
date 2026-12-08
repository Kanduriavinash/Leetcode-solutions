class Solution(object):
    def rotate(self, nums, k):
        lar=len(nums)
        tem=[0]*lar
        k=k % lar
        for i in range(k):
            tem[i]=nums[lar-k+i]
        c=0
        for j in range(k,lar):
            tem[j]=nums[c]
            c=c+1
        nums[:]=tem