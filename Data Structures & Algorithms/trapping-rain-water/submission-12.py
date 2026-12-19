class Solution:
    def trap(self, height: List[int]) -> int:
        res = 0
        p1 = 0
        p2 = len(height) - 1
        LeftMax = 0
        RightMax = 0
        while p1 <= p2:
            if LeftMax <= RightMax:
                LeftMax= max(LeftMax, height[p1])
                res += LeftMax - height[p1]
                p1 += 1
            else:
                RightMax = max(RightMax, height[p2])
                res += RightMax - height[p2]
                p2 -= 1
        return res
        