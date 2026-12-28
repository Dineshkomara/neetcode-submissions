class Solution:
    def isPalindrome(self, s: str) -> bool:
        left=0
        st=""
        for i in s:
            if i.isalnum():
                st+=i.lower()
        right=len(st)-1
        print(st)
        while left < right:
            if st[left]==st[right]:
                left+=1
                right-=1
            else:
                return False
        return True