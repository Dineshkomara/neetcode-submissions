class MedianFinder:

    def __init__(self):
        self.minheap,self.maxheap=[],[]

    def addNum(self, num: int) -> None:
        if self.maxheap and -self.maxheap[0]<num:
            heapq.heappush(self.minheap,num)
        else:
            heapq.heappush(self.maxheap,-num)
        if abs(len(self.maxheap) - len(self.minheap)) >1:
            if len(self.maxheap)>len(self.minheap):
                heapq.heappush(self.minheap,-heapq.heappop(self.maxheap))
            else: 
                heapq.heappush(self.maxheap,-heapq.heappop(self.minheap))
    def findMedian(self) -> float:
        if len(self.maxheap)>len(self.minheap):
            return -self.maxheap[0]
        elif len(self.maxheap)<len(self.minheap):
            return self.minheap[0]
        else:
            return((-self.maxheap[0]+self.minheap[0])/2)