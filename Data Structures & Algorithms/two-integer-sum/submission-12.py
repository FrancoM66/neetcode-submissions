class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        
        map = {}

        for i,num in enumerate(nums):
            res = target - num
            if res in map:
                return [map[res], i]
            map[num] = i
        