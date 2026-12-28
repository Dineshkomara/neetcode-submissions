class Solution:
    def maxArea(self, heights: List[int]) -> int:
        left=0
        n=len(heights)
        right=n-1
        maxi=float("-inf")
        while left<right:
            maxi=max(maxi,(right-left)*min(heights[left],heights[right]))
            if heights[left]<= right:
                left+=1
            else:
                right-=1
        return maxi
            