class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        while len(stones)>1:
            biggies=heapq.nlargest(2,stones)
            stones.remove(biggies[0])
            stones.remove(biggies[1])
            if abs(biggies[0]-biggies[1]):
                stones.append(abs(biggies[0]-biggies[1]))
        if stones:
            return stones[0]
        return 0