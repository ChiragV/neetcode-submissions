class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        profit=0
        i=0
        j=1
        while i<j and j<len(prices):
            if profit<prices[j]-prices[i]:
                profit=prices[j]-prices[i]
            if prices[i]<prices[j]:
                j+=1
            elif prices[i]>prices[j]:
                i+=1
                j=i+1
            else : 
                j+=1
        return profit
        