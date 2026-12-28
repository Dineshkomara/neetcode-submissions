class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        current=0
        while True:
            if nums[current]==-1:
                return current
            temp=nums[current]
            nums[current]=-1
            current=temp
        