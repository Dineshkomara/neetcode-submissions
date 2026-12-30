class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        if len(s)==0:
            return 0
        if len(s) == 1:
            return 1
        left, right = 0,1
        m = {}
        m[s[left]]=left
        res=0
        while right < len(s):
            if (s[right] in m):
                ind = m[s[right]]
                while left <= ind:
                    m.pop(s[left])
                    left+=1
            m[s[right]]=right
            res = max(res,right-left+1)
            right+=1
        return res
                
