class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        group = defaultdict(list)
        for word in strs:
            alpha = [0] * 26
            for c in word:
                alpha[ord(c)-97]+=1
            group[''.join([chr(i+97)*v for i,v in enumerate(alpha) ])].append(word)
        return [value for value in group.values()]