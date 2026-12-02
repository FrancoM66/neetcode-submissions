class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        #We only want to return true when multiple of the same number appear in nums
        #iterate through the array, using a map we will check if the key appears then return

        map = {}
        for num in nums:
            if num in map:
                return True
            map[num] = 1
        return False