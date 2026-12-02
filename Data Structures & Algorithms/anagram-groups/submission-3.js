class Solution {
    /**
     * @param {string[]} strs
     * @return {string[][]}
     */
    groupAnagrams(strs) {

        let map = new Map()

        // we are going to iterate through and sort each string
        //that will become the key in our map and we will initialize it with an empty array since we want to push the values in

        for(let i = 0; i<= strs.length - 1; i++){
            let orderedString = strs[i].split('').sort().join()
            if(!map.has(orderedString)){
                map.set(orderedString, [])
            }

            map.get(orderedString).push(strs[i])
            

        }
        return Array.from(map.values())



    }
}
