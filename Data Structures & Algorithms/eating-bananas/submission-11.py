class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        l = 1
        r = max(piles)
        res = r
        
        

        while l <= r:
            totalHrs = 0
            m = (l+r)//2
            for p in piles:
                totalHrs += math.ceil(float(p)/m)
            if totalHrs <= h:
                res = min(m, res)
                r = m-1
            else:
                l = m + 1
        return res
            
        