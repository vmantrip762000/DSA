class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        l, r = 0, 0
        output = []
        q = collections.deque()
        while r < len(nums):
            # pop out indices of smaller values from q 
            # if the right end of window in nums is greater than right end of q 
            while q and nums[q[-1]] < nums[r]:
                q.pop()
            q.append(r)

            if l > q[0]:
                q.popleft()

            if r + 1 >= k:
                output.append(nums[q[0]])
                l += 1
            r += 1
        return output        