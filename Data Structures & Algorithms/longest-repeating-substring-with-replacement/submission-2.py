class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        n=len(s)
        
        for i in range(n,-0,-1):
            for j in range(n-i):
                mapp={}
                for l in s[j:j+i+1]:
                    if l in mapp:
                        mapp[l]+=1
                    else:
                        mapp[l]=1
                if len(s[j:j+i+1])-max(mapp.values())<=k:
                    return len(s[j:j+i+1]) 

