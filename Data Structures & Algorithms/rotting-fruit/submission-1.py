class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        visited=set()
        rows,cols=len(grid),len(grid[0])
        que=deque()
        count1=0
        for i in range(rows):
            for j in range(cols):
                if grid[i][j]==2:
                    que.append((i,j))
                elif grid[i][j]==1:
                    count1+=1

        self.count=0
        def addq(i,j):
            if not 0<= i < rows or not 0<= j < cols or (i,j) in visited: return
            if grid[i][j]==1:
                que.append((i,j))
                visited.add((i,j))
                self.count+=1
            return
        time=-1
        while que:
            for _ in range(len(que)):
                b=que.popleft()
                grid[b[0]][b[1]]=2
                addq(b[0]+1,b[1])
                addq(b[0]-1,b[1])
                addq(b[0],b[1]+1)
                addq(b[0],b[1]-1)
            time+=1
        if count1 == self.count:
            if time==-1:
                return 0
            return time
        return -1