class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        n=len(prices)
        buy=0
        sell=0
        profit=0
        for i in range(n):
            buy=prices[i]
            max_profit=0
            for j in range(i+1,n):
                if max_profit<(prices[j]-buy) : 
                    max_profit = prices[j]-buy
                    sell =prices[j]
            if max_profit>profit : profit=max_profit
        return profit


            
            
            
                

            


        