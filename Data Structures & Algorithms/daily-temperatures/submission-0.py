class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        if len(temperatures)<=1:
            return [0]
        n=len(temperatures)
        st=[]
        res=[0 for _ in range(n)]
        st.append(0)
        for i in range(1,n):
            while st and temperatures[i] > temperatures[st[-1]]:
                a=st.pop()
                res[a]=i-a
            st.append(i)
        return res
            