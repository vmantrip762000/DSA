class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        l = 1
        r = max(piles)
        res = r
        
        while l <= r:
            m = (l+r)//2
            totalHrs = 0
            for p in piles:
                totalHrs += math.ceil(p/m)
            if totalHrs > h:
                l = m + 1
            else:
                res = min(r, m)
                r = m - 1
        return res
                
        