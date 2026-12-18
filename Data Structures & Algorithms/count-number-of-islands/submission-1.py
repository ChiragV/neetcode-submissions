class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        ROWS,COLS=len(grid),len(grid[0])
        directions =[[1,0],[-1,0],[0,1],[0,-1]]
        island=0

        def dfs(r,c):
            if(r<0 or r==ROWS or c<0 or c==COLS or grid[r][c]=='0'):
                return

            grid[r][c]="0" #visited
            for r1,c1 in directions:
                dfs(r+r1,c+c1)
        
        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c]=="1":
                    dfs(r,c)
                    island += 1 
        return island

