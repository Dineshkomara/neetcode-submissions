class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        if not len(nums):
            return [[]]
        perms=self.permute(nums[1:])
        res=[]
        for i in perms:
            for j in range(len(i)+1):
                p_copy=i.copy()
                p_copy.insert(j,nums[0])
                res.append(p_copy.copy())
        return res

