class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        directions =[(1,0),(-1,0),(0,1),(0,-1)];
        visited = set();
        def search(i,j):
            if i < 0 or i >= len(grid) or j <0 or j >= len(grid[0]) or grid[i][j] == 0 or (i,j) in visited:
                return 0;
            visited.add((i,j))
            return 1 + sum(search(i+x,j+y) for x,y in directions)
        maxi= 0;
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                maxi = max(search(i,j),maxi);

        return maxi