class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        lp =[]
        p =1;
        for i in nums:
            lp.append(p);
            p*= i;
        p =1
        for i in range(len(nums)-1,-1,-1):
            val = nums[i]
            nums[i]=p
            p*=val
        for i in range(len(nums)):
            nums[i] *= lp[i]
        return nums