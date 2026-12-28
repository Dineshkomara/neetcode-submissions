class Solution:
    def isValid(self, s: str) -> bool:
        op={"(":")","{":"}","[":"]"}
        st=[]
        for i in s:
            if i in op.keys():
                st.append(i)
            else:
                if st and op[st[-1]]==i:
                    st.pop()
                else:
                    return False
        if not st:
            return True
        return False