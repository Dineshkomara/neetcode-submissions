class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        
        l = [0] * 26
        for i in range(len(s)):
            l[ord(s[i])-97]+=1
            l[ord(t[i])-97]-=1
        for i in l:
            if i != 0:
                return False
        return True