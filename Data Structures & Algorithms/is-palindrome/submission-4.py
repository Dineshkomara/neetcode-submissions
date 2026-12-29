class Solution:
    def isPalindrome(self, s: str) -> bool:
        sen="".join(x.lower() for x in s if x.isalnum())
        print(sen)
        i= 0
        j = len(sen) -1
        while(i<=j):
            if sen[i]!=sen[j]:
                return False
            i+=1
            j-=1
        return True