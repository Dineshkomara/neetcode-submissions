class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        n=len(nums)
        nums.sort()
        res=[]
        for i in range(n-2):
            left=i+1
            right=n-1
            while left < right:
                s=nums[left]+nums[right]
                if s == - (nums[i]):
                    if [nums[i],nums[left],nums[right]] not in res:
                        res.append([nums[i],nums[left],nums[right]])
                    left+=1
                elif s < -(nums[i]):
                    left+=1
                else:
                    right-=1
        return res