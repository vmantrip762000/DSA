class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        res = [0] * len(temperatures)
        stack = []
        for i, t in enumerate(temperatures):
            
            while stack and stack[-1][1] < t:
                Index, temp =  stack.pop()
                res[Index] = i - Index
            stack.append([i, t])
            
        return res
        