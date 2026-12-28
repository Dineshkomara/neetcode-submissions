class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        q1,q2=[0],[heights[0]]
        n=len(heights)
        if n==1:
            return heights[0]
        maxi=0
        for i in range(1,n):
            a=-1
            while q2 and heights[i] < q2[-1]:
                a=q1.pop()
                b=q2.pop()
                maxi=max(maxi,b*(i-a))
            if a >= 0:
                q1.append(a)
            else:
                q1.append(i)
            q2.append(heights[i])
        for i,j in zip(q1,q2):
            maxi=max(maxi,j*(n-i))
        return maxi