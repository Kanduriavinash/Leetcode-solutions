class Solution(object):
    def corpFlightBookings(self, bookings, n):
        """
        :type bookings: List[List[int]]
        :type n: int
        :rtype: List[int]
        """
        res=[0]*n
        for f,l,cap in bookings:
            res[f-1]+=cap
            if l<n:
                res[l] -= cap
        
        for i in range(1,n):
            res[i]+=res[i-1]
        return res
        