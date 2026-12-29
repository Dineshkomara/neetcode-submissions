class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        m = {}
        result = []
        freq= [[] for x in range(len(nums)+1)]
        for i in nums:
            m[i] = m.get(i,0)+1
        for key, value in m.items():
            freq[value].append(key)
        for i in freq[::-1]:
            result.extend(i)
            if len(result) >=k:
                break
        
        return result[:k]