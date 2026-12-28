class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        i=0
        n=len(prices)
        j=1
        maxi=0
        while j < n:
            if prices[j]<prices[i]:
                i = j
            maxi=max(maxi,prices[j]-prices[i])
            j+=1
        return maxi
