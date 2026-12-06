class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        #create a set of the origianl array
        numSet = set(nums)
        maxl = 0
        # now parse throught the original array nums and check if left neighbor of
        # current element exists before starting count of sequence length
        for n in nums:
            if n-1 not in numSet:
                length = 0
                while (n + length) in numSet:
                    length += 1
                maxl = max(maxl, length)
        return maxl
        