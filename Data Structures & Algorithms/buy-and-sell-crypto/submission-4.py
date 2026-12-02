class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        #sliding window
        #[10,1,5,6,7,1]
        #    l     r

        l,r = 0 , 1
        maxProf = 0

        while r < len(prices):
            #was today profitable
            if prices[l] < prices[r]:
                maxProf = max(prices[r] - prices[l], maxProf)
            else:
                l = r
            r+=1
        return maxProf