class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        l=list(zip(position,speed))
        l.sort()
        print(l)
        t=[]
        st=[float("-inf")]
        res=0
        for i,j in l[::-1]:
            t=(target-i)/j
            if st and st[-1] < t:
                res+=1
                st.append(t)
        return res
