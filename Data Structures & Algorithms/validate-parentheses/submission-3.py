class Solution:
    def isValid(self, s: str) -> bool:
        op = ["{","[","("]
        que = []
        for i in s:
            if i in op:
                que.append(i)
            elif i == '}' and que and que[-1] == '{':
                que.pop()
            elif i == ']' and que and que[-1] == '[':
                que.pop()
            elif i == ')' and que and que[-1] == '(':
                que.pop()
            else:
                return False
        if len(que) == 0:
            return True
        return False