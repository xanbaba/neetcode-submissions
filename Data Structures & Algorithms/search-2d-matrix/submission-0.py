class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        start = 0
        m = len(matrix[0])
        n = len(matrix)

        end = m * n - 1

        while start <= end:
            middle = (start + end) // 2

            j = middle % m
            i = (middle - j) // m

            if matrix[i][j] == target:
                return True
            
            if matrix[i][j] < target:
                start = middle + 1
            elif matrix[i][j] > target:
                end = middle - 1

        return False
             