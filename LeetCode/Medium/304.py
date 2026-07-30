"""Given a 2D matrix matrix, handle multiple queries of the following type:

    Calculate the sum of the elements of matrix inside the rectangle defined by its upper left corner (row1, col1) and lower right corner (row2, col2).

Implement the NumMatrix class:

    NumMatrix(int[][] matrix) Initializes the object with the integer matrix matrix.
    int sumRegion(int row1, int col1, int row2, int col2) Returns the sum of the elements of matrix inside the rectangle defined by its upper left corner (row1, col1) and lower right corner (row2, col2).

You must design an algorithm where sumRegion works on O(1) time complexity."""
from typing import List
class NumMatrix:
    """
    No point in doing the brute force it gives a TLE for large operations 
    This approach uses a prefix sum to keep track of sum of values in a row and also within a column
    We can use a simple formula to calculate the required sum
    """
    
    def __init__(self, matrix: List[List[int]]):
        ROWS, COLS = len(matrix), len(matrix[0])
        # Create a padding of extra zeros for convinience and handle cases where the required sum is in the 1st row
        self.prefix_sum_matrix = [[0] * (COLS+1) for i in range(ROWS+1)]
        for i in range(len(matrix)):
            prefix = 0
            for j in range(len(matrix[0])):
                prefix += matrix[i][j]
                above = self.prefix_sum_matrix[i][j + 1]
                self.prefix_sum_matrix[i + 1][j + 1] = above + prefix
        
        for i in range(len(self.prefix_sum_matrix)):
            print(self.prefix_sum_matrix[i])
        for i in range(len(matrix)):
            print(matrix[i])

    def sumRegion(self, row1: int, col1: int, row2: int, col2: int) -> int:
        bottom_right = self.prefix_sum_matrix[row2 + 1][col2 + 1]
        above = self.prefix_sum_matrix[row1][col2 + 1]
        top_left = self.prefix_sum_matrix[row1][col1]
        left = self.prefix_sum_matrix[row2 + 1][col1]
        # We add the top left to ensure since we subtract it twice
        return bottom_right - above - left + top_left 
print(NumMatrix([[-4,-5]]).sumRegion(0,0,0,0))