class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        
        l = 1
        r = max(piles)
        res = l
        while l <= r:
            m = (l + r)//2
            totalHrs = 0
            for p in piles:
                totalHrs += math.ceil(float(p)/m)
            if totalHrs <= h:
                res = m
                r = m - 1
            else:
                l = m + 1
        return res

        