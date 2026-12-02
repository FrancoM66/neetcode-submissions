class Solution {
    /**
     * @param {number[]} nums
     * @return {number[]}
     */
    productExceptSelf(nums) {

        let output = Array(nums.length).fill(1)
        let prefix = 1
        for (let i = 0 ; i <= nums.length - 1 ; i++){
            output[i] = prefix
            prefix = nums[i] * prefix


        }
        let postfix= 1
        for (let j = nums.length -1 ; j >= 0 ; j--){
            output[j] = output[j] * postfix
            postfix = nums[j] * postfix
        }
       
        return output
    }
}
