class MinStack:

    def __init__(self):
        self.st=[]
        self.minst=[]
        self.mini=float('inf')

    def push(self, val: int) -> None:
        self.st.append(val)
        self.mini=min(val,self.mini)
        self.minst.append(self.mini)

    def pop(self) -> None:
        self.st.pop()
        self.minst.pop()
        if self.minst:
            self.mini=self.minst[-1]
        else:
            self.mini=float("inf")

    def top(self) -> int:
        return self.st[-1]

    def getMin(self) -> int:
        return self.mini
