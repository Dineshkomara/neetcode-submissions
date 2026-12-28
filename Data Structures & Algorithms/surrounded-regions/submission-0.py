class Solution:
    def solve(self, board: List[List[str]]) -> None:
        rows,cols=len(board),len(board[0])
        d=[1,0,-1,0,1]
        borders=set()
        visited=set()
        d=[1,0,-1,0,1]
        for i in range(cols):
            if board[0][i] == "O":
                borders.add((0,i))
            if board[rows-1][i] == "O":
                borders.add((rows-1,i))
        for i in range(rows):
            if board[i][0] == "O":
                borders.add((i,0))
            if board[i][cols-1] == "O":
                borders.add((i,cols-1))
        def dfs(i,j):
            if 0<= i < rows and 0<= j < cols and (i,j) not in visited and board[i][j]=="O":
                visited.add((i,j))
                for k in range(4):
                    dfs(i+d[k],j+d[k+1])
        for i,j in borders:
            dfs(i,j)
        for i in range(rows):
            for j in range(cols):
                if board[i][j]=="O" and (i,j) not in visited:
                    board[i][j]="X"
