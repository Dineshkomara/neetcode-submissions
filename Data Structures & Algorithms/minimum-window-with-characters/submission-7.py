class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if len(t) > len(s):
            return ""

        m = {}
        for i in t:
            m[i] = m.get(i,0)+1
        
        left = 0
        right = 0
        p ={}

        ans = (0,len(s)+1)
        count = len(m)
        match =0

        while right < len(s):
            letter = s[right]

            if letter in m:
                p[letter]=p.get(letter,0)+1

                if(p[letter] == m[letter]):
                    match+=1

                while match == count:

                    if right-left+1 < ans[1]-ans[0]:
                        ans = (left,right+1)
                    if s[left] in p:
                        p[s[left]]-=1
                        if p[s[left]] < m[s[left]]:
                            match -= 1
                                              
                    left+=1
            right+=1
        if ans != (0,len(s)+1):
            return s[ans[0]:ans[1]]
        return ""
