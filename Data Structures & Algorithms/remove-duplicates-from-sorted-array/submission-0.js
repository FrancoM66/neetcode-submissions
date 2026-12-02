class Solution {
    /**
     * @param {number[]} nums
     * @return {number}
     */
    removeDuplicates(nums) {
        //[1,1,2,3,4]
        let left = 1
        let right = 1

        for(right; right<=nums.length-1; right++){
            if(nums[right] != nums[right-1]){
                nums[left] = nums[right]
                left++
            }
        }
        return left
    }
}
