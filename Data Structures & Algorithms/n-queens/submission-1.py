class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:
        self.combo=[]
        cols=set()
        pdiag=set()
        ndiag=set()
        self.res=[]
        visited=[]
        def dfs(i):
            if i >= n:
                self.res.append(self.combo.copy())
                return
            for j in range(n):
                if j not in cols and i-j not in pdiag and i+j not in ndiag:
                    self.combo.append('.'*j + 'Q' + '.'*(n-j-1) )
                    cols.add(j)
                    pdiag.add(i-j)
                    ndiag.add(i+j)
                    dfs(i+1)
                    cols.remove(j)
                    pdiag.remove(i-j)
                    ndiag.remove(i+j)
                    self.combo.pop()
        dfs(0)
        return self.res