class Solution:
    def countPaths(self, grid: List[List[int]]) -> int:
        ROWS,COLS=len(grid),len(grid[0])
        dir=[[1,0],[-1,0],[0,1],[0,-1]]

        def dfs(r,c):
            if(r<0 or r==ROWS or c<0 or c==COLS 
            or grid[r][c]==1 #rocks
            or grid[r][c]==3 #already visited
            ):
                return 0
            if( r==ROWS-1 and c==COLS-1):
                return 1
            grid[r][c]=3 #marking as visited
            count=0
            for r1,c1 in dir:
                count+= dfs(r+r1,c+c1)
            grid[r][c]=0 #backtrack
            return count
        return dfs(0,0);
        