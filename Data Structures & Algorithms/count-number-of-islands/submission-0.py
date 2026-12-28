class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        self.res=0
        def dfs(i,j):
            if not 0<= i < len(grid) or not 0<= j < len(grid[0]): return False
            if grid[i][j] == "0": return False
            grid[i][j]="0"
            dfs(i+1,j)
            dfs(i,j+1)
            dfs(i-1,j)
            dfs(i,j-1)
            return True
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if dfs(i,j):
                    self.res+=1
        return self.res