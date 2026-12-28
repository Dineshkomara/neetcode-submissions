class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        self.res=[]
        self.combo=[]
        self.s=0
        def dfs(i):
            if i >= len(nums) or self.s>=target:
                if self.s==target:
                    self.res.append(self.combo.copy())
                return
            self.combo.append(nums[i])
            self.s+=nums[i]
            dfs(i)
            self.combo.remove(nums[i])
            self.s-=nums[i]
            dfs(i+1)
        dfs(0)
        return self.res