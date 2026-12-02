class Solution {
    /**
     * @param {string[]} strs
     * @return {string[][]}
     */
    groupAnagrams(strs) {
        //For 1 anagram we are able to solve it by sorting the strings 
        //then doing equallity
        //Another way to solve for 1 is to create a hash map but that only works when having only 2 strings to compare
        //Maybe we can do a hash of sorted? 
        //Create a hash map then sort the string then check if that string is in the map
        //first string will always be in a group

        // let map = new Map()
        // let output = []
        // let mapIndex = 0
        // for(let i = 0; i <= strs.length - 1; i++){
        //     console.log(i, map, strs[i])
        //     //loop to populate our MAP
        //     let sortedArray = Array.from(strs[i]).sort().join('')
        //     console.log(sortedArray,map.get(sortedArray))
        //     let mapValue = map.has(sortedArray)
        //     if(mapValue){
        //         console.log("We are inside the else", mapValue)
        //         output[map.get(sortedArray)].push(strs[i])
        //     } else {
        //     //we want to first push that value with the index
        //     map.set(sortedArray, mapIndex)
        //     mapIndex = mapIndex + 1
        //     output.push([strs[i]])

        //     }



        // }
        // console.log(map, mapIndex, output)

        // return output

        let map = new Map()
        for (const str of strs){
            let key = str.split('').sort().join()

            //we can create a map of string, string[]
            if(!map.has(key)){
                map.set(key, [])
            }

            map.get(key).push(str)
        }   

        return Array.from(map.values())

    }
}
