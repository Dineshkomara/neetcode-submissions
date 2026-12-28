class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s2)<len(s1):
            return False
        mapp1={}
        mapp2={}
        for i in range(26):
            mapp1[chr(ord('a')+i)]=0
            mapp2[chr(ord('a')+i)]=0
        for i in s1:
            mapp1[i]+=1
        n=len(s1)
        m=len(s2)
        left=0
        right=0
        while right < m:
            if right-left+1 == n:
                mapp2[s2[right]]+=1
                if mapp2==mapp1:
                    return True
                mapp2[s2[left]]-=1
                left+=1
                right+=1
            else:
                mapp2[s2[right]]+=1
                right+=1
        return False

