class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        l,r = 0 ,1
        maxProf = 0


        while r < len(prices):
            #is it profitable?
            if prices[l] < prices[r]:
                maxProf = max(prices[r] - prices[l], maxProf)
            else:
                l = r
            r+=1
            

        return maxProf
            