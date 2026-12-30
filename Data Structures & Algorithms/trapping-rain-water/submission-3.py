class Solution:
    def trap(self, height: List[int]) -> int:
        leftmax=[]
        rightmax=[]
        mh=0
        for i in height:
            mh = max(mh,i)
            leftmax.append(mh)
        mh = 0
        for i in range(len(height)-1,-1,-1):
            mh = max(mh,height[i])
            rightmax.append(mh)
        rightmax=rightmax[::-1]
        res = 0
        for i in range(len(height)):
            res += min(leftmax[i],rightmax[i])-height[i]
        return res
        