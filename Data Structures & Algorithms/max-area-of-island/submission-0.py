class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        ROWS,COLS=len(grid),len(grid[0])
        dir=[[0,1],[1,0],[-1,0],[0,-1]]

        def dfs(r,c):
            if r<0 or c<0 or r==ROWS or c==COLS or grid[r][c]==0 or grid[r][c]==3 :
                return 0
            
            total=1
            grid[r][c]=3
            for r1,c1 in dir:
                total += dfs(r+r1, c+c1)
            return total

        area = 0
        for r in range(ROWS):
            for c in range(COLS):
                area = max(area, dfs(r, c))
        return area