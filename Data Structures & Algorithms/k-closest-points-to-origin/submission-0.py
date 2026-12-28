class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        closest=[]
        for i in points:
            d=(i[0]**2+i[1]**2)**0.5
            heapq.heappush(closest,(-d,i))
            if len(closest)>k:
                heapq.heappop(closest)
        return [x for _,x in closest]