class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        if not digits:
            return []
        data={2:'abc',3:'def',4:'ghi',5:'jkl',6:'mno',7:'pqrs',8:'tuv',9:'wxyz'}
        self.res,self.combo=[],[]
        def dfs(i,s):
            if i>= len(digits):
                self.res.append(s)
                return
            digit=int(digits[i])
            for letter in data[digit]:
                dfs(i+1,s+letter)
        dfs(0,"")
        return self.res
