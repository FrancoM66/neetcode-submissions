class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        # Three sum is just 2 sum with a loop ontop
        # Should not contain any dups
        # We should leverage a sorted array
        # Will allow us to use a two pointer strat

        res = []
        nums.sort()

        for i,a in enumerate(nums):
            if i > 0 and nums[i - 1] == a:
                continue
            #use two pointer as if it were 2 sum
            l,r = i + 1, len(nums) - 1

            while l < r:
                threeSum = a + nums[l] + nums[r]
                if threeSum > 0:
                    r-=1
                elif threeSum < 0:
                    l+=1
                else:
                    res.append([a, nums[l], nums[r]])
                    l += 1
                    while nums[l] == nums[l-1] and l < r:
                        l+=1
        return res