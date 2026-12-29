class Solution:

    def encode(self, strs: List[str]) -> str:
        res = ""
        for i in strs:
            res += str(len(i))+'@' + i
        return res
    def decode(self, s: str) -> List[str]:
        index =0
        res =[]
        while index < len(s):
            count = ""
            while (s[index] != '@'):
                count += s[index];
                index+=1
            index+=1
            res.append(s[index: index+int(count)])
            index=index+int(count)
        return res
            