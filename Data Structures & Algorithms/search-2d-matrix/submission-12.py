class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        top, bottom = 0, len(matrix) - 1
        l, r = 0, len(matrix[0]) - 1
        while top <= bottom:
            m = (top + bottom)//2
            if target < matrix[m][0]:
                bottom = m - 1
            elif target > matrix[m][-1]:
                top = m + 1
            else:
                break
        if top > bottom:
            return False

        mid_r = (top + bottom)//2
        while l <= r:
            m = (l + r)//2
            if target > matrix[mid_r][m]:
                l = m + 1
            elif target < matrix[mid_r][m]:
                r = m - 1
            else:
                return True
        return False
        