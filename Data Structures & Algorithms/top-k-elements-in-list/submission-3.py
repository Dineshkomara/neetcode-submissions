class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        m = {}
        for i in nums:
            m[i] = m.get(i,0)+1
        s= dict(sorted(m.items(),key = lambda x: x[1], reverse = True))
        return list(s.keys())[:k]