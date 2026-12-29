class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        group = defaultdict(list)
        for word in strs:
            group[''.join(sorted(word))].append(word)
        return [value for value in group.values()]