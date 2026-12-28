class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        a=list(s)
        b=list(t)
        for i in a:
            if i in b:
                b.remove(i)
            else:
                return False
        if not len(b):
            return True
        return False