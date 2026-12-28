class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        rows,cols=len(grid),len(grid[0])
        dir=[1,0,-1,0,1]
        visited=set()
        que=deque()
        dist=0
        def queadd(a,b):
            if not 0<= a<rows or not 0<= b< cols:return
            if grid[a][b]==2147483647:
                que.append((a,b))
            return
        for i in range(rows):
            for j in range(cols):
                if grid[i][j]==0:
                    que.append((i,j))
        while que:
            for _ in range(len(que)):
                block=que.popleft()
                grid[block[0]][block[1]]=min(dist,grid[block[0]][block[1]])
                for k in range(4):
                    queadd(block[0]+dir[k],block[1]+dir[k+1])
            dist+=1


        

            