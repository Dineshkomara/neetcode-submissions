class Solution:
    def isPalindrome(self, s: str) -> bool:
        l=0
        r=len(s)-1
        while l<=r:
            print(s[l], s[r])
            if self.isan(s[l].lower()) and self.isan(s[r].lower()) and s[l].lower() == s[r].lower():
                l+=1
                r-=1
            elif not self.isan(s[l].lower()):
                l+=1
            elif not self.isan(s[r].lower()):
                r-=1
            else:
                return False
        return True
    def isan(self,c):
        if('a'<= c <= 'z' or '0'<= c <= '9'):
            return True
        return False