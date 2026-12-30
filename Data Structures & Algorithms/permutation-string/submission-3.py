class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s2) < len(s1):
            return False
        s1map=[0]*26
        for i in s1:
            s1map[ord(i)-ord('a')]+=1
        left = 0
        right = 0
        s2map = [0]*26
        while(right < len(s1)):
            s2map[ord(s2[right])-ord('a')]+=1
            right+=1
        while right < len(s2):
            if s2map == s1map:
                return True
            s2map[ord(s2[right])-ord('a')]+=1
            s2map[ord(s2[left])-ord('a')]-=1
            right+=1
            left+=1
        if s2map == s1map:
            return True
        return False