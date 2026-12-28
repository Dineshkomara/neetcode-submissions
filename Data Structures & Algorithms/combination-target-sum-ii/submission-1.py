class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        candidates.sort()
        self.res=[]
        self.combo=[]
        self.s=0
        def dfs(i):
            if i >= len(candidates) or self.s>=target:
                if self.s==target:
                    if self.combo not in self.res:
                        self.res.append(self.combo.copy())
                return
            self.combo.append(candidates[i])
            self.s+=candidates[i]
            dfs(i+1)
            self.combo.remove(candidates[i])
            self.s-=candidates[i]
            dfs(i+1)
        dfs(0)
        return self.res