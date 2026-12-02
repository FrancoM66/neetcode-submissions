class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        #iterate through all indexes 
        #find a difference amount target - nums[i]
        # if the difference is in the hashmap then i know that its my solution and we return the index

        array = {}

        for i , num in enumerate(nums):
            dif = target - num
            if dif in array:
                return [array[dif], i]
            array[num] = i

        print(array)
        return array

