class Solution:
    def trap(self, height: List[int]) -> int:
        n=len(height)
        l=[[0,0] for i in range(n)]
        maxi=0
        for i in range(n):
            l[i][0]=maxi
            maxi=max(maxi,height[i])
        maxi=0
        for i in range(n-1,-1,-1):
            l[i][1]=maxi
            maxi=max(maxi,height[i])
        res=0
        for i in range(n):
            w=min(l[i][0],l[i][1])-height[i]
            if not w < 0:
                res+=w
        return res