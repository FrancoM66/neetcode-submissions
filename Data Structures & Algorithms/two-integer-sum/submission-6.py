class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        map = {}

        for i in range(len(nums)):
            #we know that [3,4,5,6] want to find 7
            # we can calc to see if the difference is inside of our map
            # if it is then we know we have a solution
            dif = target - nums[i]
            if dif in map:
                return [map.get(dif), i]
            map[nums[i]] = i
    

        