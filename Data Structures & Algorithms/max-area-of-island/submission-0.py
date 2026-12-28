class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        self.res=0
        self.rows,self.cols=len(grid),len(grid[0])
        self.directions=[1,0,-1,0,1]
        def dfs(i,j):
            if (not 0<= i < self.rows or not 0<= j < self.cols) or not grid[i][j]: return
            self.area+=1
            grid[i][j]=0
            self.res=max(self.res,self.area)
            for k in range(4):
                dfs(i+self.directions[k],j+self.directions[k+1])
        for i in range(self.rows):
            for j in range(self.cols):
                self.area=0
                dfs(i,j)
        return self.res

            