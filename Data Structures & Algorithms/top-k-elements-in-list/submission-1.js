class Solution {
    /**
     * @param {number[]} nums
     * @param {number} k
     * @return {number[]}
     */
    topKFrequent(nums, k) {

        //use a map
        //for every instance of each number we are going to increment the count

        let map = new Map()

        for(let i = 0; i <= nums.length - 1; i++){

            if(map.has(nums[i])){
                map.set(nums[i], map.get(nums[i]) + 1)
            } else {
                map.set(nums[i], 1)
            }

        }

        const resp = [...map.entries()].sort((a,b) => b[1] - a[1]).splice(0,k).map(([key]) => key)

        return resp

    }
}
