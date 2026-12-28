class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        if not digits:
            return []
        data={2:'abc',3:'def',4:'ghi',5:'jkl',6:'mno',7:'pqrs',8:'tuv',9:'wxyz'}
        self.res,self.combo=[],[]
        def dfs(i):
            if i>= len(digits):
                self.res.append("".join(self.combo))
                return
            digit=int(digits[i])
            for letter in data[digit]:
                self.combo.append(letter)
                dfs(i+1)
                self.combo.pop()
        dfs(0)
        return self.res
