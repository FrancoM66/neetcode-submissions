class Solution {
    /**
     * @param {number[]} nums
     * @param {number} target
     * @return {number[]}
     */
    twoSum(nums, target) {
    //   for(let i = 0; i < nums.length- 1 ; i++){
    //     for(let j = i + 1; j <= nums.length; j++){
    //         if(nums[i]+ nums[j] === target){
    //             return [i,j]
    //         }
    //     }
    //   }

    let map = new Map()
    for(let i = 0; i<= nums.length -1; i++){
        //nums[i] - target <- inside of map then we can take the index of the found map value + i and that will be our return
        let difference = target - nums[i]
        
        if(map.has(difference)) return [map.get(difference), i]

        map.set(nums[i], i)

    }
    


    }
}
