class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        right=max(piles)
        left=1
        res=right
        while left <= right:
            mid=(left+right)//2
            s=0
            for i in piles:
                s+=(i//mid)+((i%mid) != 0)
            if s <= h:
                res=mid
                right = mid-1
            else:
                left = mid+1
        return res