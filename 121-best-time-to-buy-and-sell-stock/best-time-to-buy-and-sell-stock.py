class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        if all(prices[i]>=prices[i+1] for i in range(len(prices)-1)):
            return 0
        buy=prices[0]
        profit=0
        for sell in prices:
            if buy>sell:
                buy=sell
            profit=max(profit,sell-buy)    
        return profit
             
        

        
            
            
        