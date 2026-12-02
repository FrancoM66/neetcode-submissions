class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if len(nums) == 0:
            return 0
            
        sortedArray = sorted(set(nums))
        maxCount, count = 1,1

        for i in range(len(sortedArray) - 1):
            if sortedArray[i + 1] == sortedArray[i] + 1:
                count += 1
                maxCount = max(maxCount, count)

            else:
                count = 1
        return maxCount