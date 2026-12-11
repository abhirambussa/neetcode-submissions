class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        l = 0
        h = len(matrix[0])*len(matrix)-1
        while l <= h:
            m = (l+h)//2
            a = m//len(matrix[0])
            b = m% len(matrix[0])
            if matrix[a][b] == target:
                return True
            elif matrix[a][b] > target:
                h = m -1
            else:
                l = m + 1

        return False