class Solution:
    def sortColors(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        
        # we know the elements are bounded 
        # good idea to use bucket sort here

        values = [0,0,0]

        for num in nums:
            values[num] += 1
        
        # now we need to iterate through and update the amount

        i = 0

        for j in range(len(values)):
            for k in range(values[j]):
                nums[i] = j
                i+=1
