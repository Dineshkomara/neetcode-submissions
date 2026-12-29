class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        lp =[]
        rp =[]
        p =1;
        for i in nums:
            lp.append(p);
            p*= i;
        p =1
        for i in nums[::-1]:
            rp.append(p)
            p*=i
        rp = rp[::-1]
        for i in range(len(nums)):
            nums[i] = lp[i]*rp[i]
        return nums