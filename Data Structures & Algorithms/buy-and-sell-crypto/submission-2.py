class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        l = 0
        r = l+1
        minimum = prices[l]
        maximum = 0
        while(r<len(prices)):
            if(prices[r]<prices[l]):
                minimum = min(minimum, prices[r])
                if(minimum == prices[r]):
                    l=r
                r+=1
                continue
            maximum = max(prices[r]-minimum,maximum)
            r+=1
        return maximum
