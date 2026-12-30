class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        left=0
        right=0
        m= [0]*26
        res = 0
        while (right < len(s)):
            
            
            m[ord(s[right])-ord("A")]+=1
            while right-left+1-max(m) > k:
                m[ord(s[left])-ord('A')]-=1
                left+=1
            res= max(res, right-left+1)
            right+=1
        return res
            