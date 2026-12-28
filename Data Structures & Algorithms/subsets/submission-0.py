class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        self.res=[]
        self.combo=[]
        def dfs(ind):
            if ind >= len(nums):
                self.res.append(self.combo.copy())
                return
            self.combo.append(nums[ind])
            dfs(ind+1)
            self.combo.remove(nums[ind])
            dfs(ind+1)
        dfs(0)
        return self.res
