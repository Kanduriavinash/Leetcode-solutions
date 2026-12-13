class Solution(object):
    def checkSubarraySum(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: bool
        """
        seen_remainders = {0: -1}
        running_sum = 0
        
        for i, num in enumerate(nums):
            running_sum += num
            rem = running_sum % k
            
            if rem in seen_remainders:
                if i - seen_remainders[rem] >= 2:
                    return True
            else:
                seen_remainders[rem] = i
                
        return False
