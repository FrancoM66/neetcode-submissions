class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        #We only want to return true when multiple of the same number appear in nums
        #iterate through the array, using a set we will check if the key appears then return

        setValues = set()
        for num in nums:
            if num in setValues:
                return True
            setValues.add(num)
        return False