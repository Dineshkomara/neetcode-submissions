class Solution:
    def search(self, nums: List[int], target: int) -> int:
        l=0
        r=len(nums)-1
        while l<r:
            mid=(l+r)//2
            if nums[mid]==target:
                return mid
            if (nums[mid] > nums[r] and (nums[l] > target or nums[mid] < target)) or (nums[mid] <= nums[r] and (nums[mid]< target <= nums[r])):
                l=mid+1
            else:
                r=mid-1
        mid=(l+r)//2
        if nums[mid]==target:
            return mid
        return -1