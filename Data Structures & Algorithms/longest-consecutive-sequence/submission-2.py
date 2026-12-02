class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if len(nums) == 0:
            return 0

        sortedArray = sorted(set(nums))
        maxCount = 1
        count = 1
   
        for i in range(len(list(sortedArray)) - 1):
            if maxCount < count :
                maxCount = count
            
            if(sortedArray[i + 1] == sortedArray[i] + 1 ):
                print(sortedArray[i + 1], sortedArray[i] + 1 )
                count += 1
            else:
                count = 1

        if maxCount < count :
                maxCount = count    

        return maxCount
            