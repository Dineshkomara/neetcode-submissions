class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        rm=[0]*len(prices)
        m=0
        for i in range(len(prices)-1,-1,-1):
            rm[i]= m =max(m,prices[i])
        res =0
        for i in range(len(prices)):
            res = max(res, rm[i]-prices[i])
        return res
