class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        # we could take the product of all and then divide by the number
        #We can also use the prefix and postfix strategy 
        res = [1] * len(nums)

        prefix = 1

        for i in range(len(nums)):
        
            res[i] = prefix
            prefix *= nums[i]

        postfix = 1

        for i in range(len(nums) -1 , -1, -1):
            print(res[i], postfix)
            #position we are in will get multiplied by the postfix
            res[i] *= postfix
            postfix *= nums[i]
        return res