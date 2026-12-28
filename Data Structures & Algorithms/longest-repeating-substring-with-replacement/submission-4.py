class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        n=len(s)
        i=0
        j=0
        mapp={}
        for l in range(26):
            mapp[chr(ord('A')+l)]=0
        maxi=0
        while j < n:
            mapp[s[j]]+=1
            if j - i - max(mapp.values()) +1 <= k:
                maxi=max(maxi,j-i+1)
                j+=1
            else:
                mapp[s[i]]-=1
                mapp[s[j]]-=1
                i+=1
        return maxi
            

