class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        setVals = set()
        for num in nums:
            if num in setVals:
                return True
            setVals.add(num)
        return False

        