class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        dic={}
        for i in nums:
            if i in dic:
                dic[i]+=1
            else:
                dic[i]=1
        res = sorted(dic.items(),key= lambda x:x[1], reverse=True)
        print(res)
        return list(x[0] for x in res)[:k]