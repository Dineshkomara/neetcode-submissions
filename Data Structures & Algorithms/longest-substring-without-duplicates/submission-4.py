class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        if len(s)<=1:
            return len(s)
        n=len(s)
        mapp={}
        maxi=1
        left=0
        mapp[s[left]]=0
        right=1
        while right < n:
            print(left,right,s[right])
            if s[right] not in mapp:
                mapp[s[right]]=right
                maxi=max(maxi,right-left+1)
                right+=1
            else:
                if left <= mapp[s[right]]:
                    left=mapp[s[right]]+1
                else:
                    maxi=max(maxi,right-left+1)
                mapp[s[right]]=right
                right+=1
        return maxi