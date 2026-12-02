class Solution {
    /**
     * @param {number[]} nums
     * @param {number} k
     * @return {number[]}
     */
    topKFrequent(nums, k) {
        let map = new Map()

        for(const num of nums){
         
            if(!map.has(num)){
                map.set(num, 1)
            }else {
                let currentVal = map.get(num)
                map.set(num, currentVal + 1)
            }
         
        }
        const topKVals = [...map.entries()].sort((a,b) => b[1] - a[1]).slice(0,k).map(([key]) => key)
      
        return topKVals
    }
}
