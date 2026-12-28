class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        self.res=[]
        self.combo=[]
        def dfs(i):
            if i>= len(nums):
                if self.combo not in self.res:
                    self.res.append(self.combo.copy())
                return
            self.combo.append(nums[i])
            dfs(i+1)
            self.combo.remove(nums[i])
            dfs(i+1)
        dfs(0)
        return self.res