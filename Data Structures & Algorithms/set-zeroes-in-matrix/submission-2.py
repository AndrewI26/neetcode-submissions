class Solution:
    def setZeroes(self, matrix: List[List[int]]) -> None:
        for row in range(len(matrix)):
            for col in range(len(matrix[0])):
                if matrix[row][col] == 0:
                    for row_u in range(len(matrix)):
                        if matrix[row_u][col] != 0:
                            matrix[row_u][col] = "X"
                    for col_u in range(len(matrix[0])):
                        if matrix[row][col_u] != 0:
                            matrix[row][col_u] = "X"
        
        for row in range(len(matrix)):
            for col in range(len(matrix[0])):
                if matrix[row][col] == "X":
                    matrix[row][col] = 0
