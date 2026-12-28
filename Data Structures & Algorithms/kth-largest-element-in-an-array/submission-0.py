class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        klargest=[]
        for i in nums:
            heapq.heappush(klargest,i)
            if len(klargest)>k:
                heapq.heappop(klargest)
        return heapq.heappop(klargest)