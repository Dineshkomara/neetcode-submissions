class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        res = []
        nums.sort()
        for i in range(len(nums)-2):
            if i>0 and nums[i-1]== nums[i]:
                continue
            left = i+1
            right = len(nums)-1
            while left < right:
                s = nums[left] +nums[right]+ nums[i]
                if s == 0:
                    res.append([nums[i],nums[left], nums[right]])
                    left+=1
                    while nums[left-1]==nums[left] and left < right:
                        left+=1
                elif s > 0:
                    right-=1
                else: left+=1
        return res

