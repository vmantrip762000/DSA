class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        charSet = set(nums)
        res = 0
        for n in nums:
            #look for left neighbor in the set
            #Time Complexity: O(1)
            if n - 1 not in charSet:
                length = 0
                while n + length in charSet:
                    length += 1
                res = max(res, length)
        return res
                 



        