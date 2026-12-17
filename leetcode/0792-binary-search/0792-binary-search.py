class Solution(object):
    def search(self, nums, target):
        """
        :type nums: List[int]
        :type target: int
        :rtype: int
        """
        low=0
        high=len(nums)-1
        mid=(low+high)//2
        while low<=high:
            if nums[mid] < target:
                low=mid+1
                mid=(low+high)//2
            elif nums[mid] > target:
                high=mid-1
                mid=(low+high)//2
            elif nums[mid] == target:
                return mid
        return -1
        