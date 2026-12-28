class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        pacific,atlantic=set(),set()
        rows,cols=len(heights),len(heights[0])
        d=[1,0,-1,0,1]
        def dfs(i,j,visited,h):
            if 0<= i < rows and 0<= j<cols and (i,j) not in visited and heights[i][j] >= h:
                visited.add((i,j))
                for k in range(4):
                    dfs(i+d[k],j+d[k+1],visited,heights[i][j])
        for i in range(rows):
            dfs(i,0,pacific,0)
            dfs(i,cols-1,atlantic,0)
        for i in range(cols):
            dfs(0,i,pacific,0)
            dfs(rows-1,i,atlantic,0)
        res=[]
        for i,j in pacific & atlantic:
            res.append([i,j])
        return res