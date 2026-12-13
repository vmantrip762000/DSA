class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        numSet = set(nums)
        res = 0
        for n in nums:
            #look for left neighbor in the set
            #Time Complexity: O(1) for a set lookup
            if n - 1 not in numSet:
                length = 0
                while n + length in numSet:
                    length += 1
                res = max(res, length)
        return res
                 



        