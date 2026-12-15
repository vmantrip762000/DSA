class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        A, B = nums1, nums2
        length = len(A) + len(B)
        if len(B) < len(A):
            A, B = B, A
        half = length // 2
        l, r = 0, len(A) - 1
        while True:
            i = (l + r)//2
            j = half - i - 2

            ALeft = A[i] if i >= 0 else float("-inf")
            ARight = A[i+1] if i+1 < len(A) else float("inf")
            BLeft = B[j] if j >= 0 else float("-inf")
            BRight = B[j+1] if j+1 < len(B) else float("inf")

            if ALeft <= BRight and BLeft <= ARight:
                if length % 2 == 0:
                    return (max(ALeft, BLeft) + min(ARight, BRight)) /2
                return min(ARight, BRight)
            elif ALeft < BRight:
                l = i + 1
            else:
                r = i - 1      
        