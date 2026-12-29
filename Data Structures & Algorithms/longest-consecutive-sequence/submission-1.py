class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        seq = set(nums)
        res = 0
        for i in seq:
            l=1
            if i-1 in seq:
                continue
            else:
                val=i+1
                while val in seq:
                    l+=1
                    val+=1
            res= max(res,l)
        return res
        
        