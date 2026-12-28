class Solution:

    def encode(self, strs: List[str]) -> str:
        res=""
        for i in strs:
            res+= str(len(i))+'#'+i
        return res
    def decode(self, s: str) -> List[str]:
        n=len(s)
        i=0
        res=[]
        while i < n:
            j=i
            while s[j] != '#':
                j+=1
            length=int(s[i:j])
            res.append(s[j+1:j+1+length])
            i = j+length +1
        return res
        