class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        st=[]
        op=0
        cl=0
        res=[]
        def func(op,cl):
            if op == cl == n:
                res.append("".join(st))
                return
            if op < n:
                st.append("(")
                func(op+1,cl)
                st.pop()
            if cl < op:
                st.append(")")
                func(op,cl+1)
                st.pop()
        func(op,cl)
        return res