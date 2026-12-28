class Solution:
    def trap(self, height: List[int]) -> int:
        maxleft=height[0]
        maxright=height[-1]
        left=0
        right=len(height)-1
        res=0
        while left < right:
            if maxleft<=maxright:
                left+=1
                if height[left] < min(maxleft,maxright):
                    res+=min(maxleft,maxright)-height[left]
                maxleft=max(maxleft,height[left])
            else:
                right-=1
                if height[right] < min(maxleft,maxright):
                    res+=min(maxleft,maxright)-height[right]
                maxright=max(maxright,height[right])
        return res