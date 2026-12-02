class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
       
       #if the array is empty we know there arent any consecutive ints
        if len(nums) == 0:
            return 0
        # We know that we dont care if we have dups so using a set is optimal we also want to sort the indexes

        numsSet = set(nums)
        maxCount = 0

        for num in numsSet:
            #find the start of a sequence
            if (num - 1) not in numsSet:
                currentNum = 0
                while (num + currentNum) in numsSet:
                    currentNum += 1
                maxCount = max(currentNum, maxCount)

        return maxCount
            