class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        count = {}

        for num in nums:
            if count.get(num):
                count[num] = count.get(num) + 1
            else:
                count[num] = 1
        return  max(count, key=count.get)