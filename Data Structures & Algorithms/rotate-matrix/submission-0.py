class Solution:
    def rotate(self, matrix: list[list[int]]) -> None:
        """Rotate an n x n matrix 90 degrees clockwise in place."""
        n = len(matrix)

        # Step 1: Transpose (swap across the main diagonal)
        for i in range(n):
            for j in range(i, n):
                matrix[i][j], matrix[j][i] = matrix[j][i], matrix[i][j]

        # Step 2: Reverse each row (horizontal flip)
        for i in range(n):
            for j in range(n // 2):
                matrix[i][j], matrix[i][n - 1 - j] = matrix[i][n - 1 - j], matrix[i][j]

        