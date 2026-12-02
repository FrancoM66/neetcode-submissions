class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        map = {}

        for num in nums:
            if num not in map:
                map[num] = num
            else:
                return True
        
        return False