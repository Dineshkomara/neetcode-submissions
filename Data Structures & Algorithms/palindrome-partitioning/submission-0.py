class Solution:
    def partition(self, s: str) -> List[List[str]]:
        self.res=[]
        self.partitions=[]
        def dfs(i):
            if i >= len(s):
                self.res.append(self.partitions.copy())
                return
            for j in range(i,len(s)):
                if self.ispalim(s,i,j):
                    self.partitions.append(s[i:j+1])
                    dfs(j+1)
                    self.partitions.pop()
        dfs(0)
        return self.res
    def ispalim(self,s,i,j):
        while i < j:
            if s[i] != s[j]:
                return False
            i,j=i+1,j-1
        return True

