class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        self.word=word
        self.visited=[]
        self.r=len(board)
        self.c=len(board[0])
        def dfs(i,j,c):
            if not 0<=i<self.r or not 0<=j<self.c or (i,j) in self.visited:
                return False
            if board[i][j] != self.word[c]:
                return False
            self.visited.append((i,j))
            if c==len(self.word)-1:
                self.visited.remove((i,j))
                return True
            if (dfs(i+1,j,c+1) or dfs(i-1,j,c+1) or dfs(i,j+1,c+1) or dfs(i,j-1,c+1)):
                self.visited.remove((i,j))
                return True
            self.visited.remove((i,j))
            return False
        for i in range(self.r):
            for j in range(self.c):
                if dfs(i,j,0):
                    return True
        return False