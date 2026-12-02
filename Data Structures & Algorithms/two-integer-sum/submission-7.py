class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # There is the brute force solution
        # we iterate i and j times over the array and we check if we have hit the target.
        # We want to limit the amount of iterating to 1 possibly
        # Using a hashmap would probably be benefitial.
        # target - num @ index i if this is in our map then we know that is our answer.

        map = {}

        for i in range(len(nums)):
            difference = target - nums[i]
            if difference in map:
                return [map.get(difference), i]
            map[nums[i]] = i