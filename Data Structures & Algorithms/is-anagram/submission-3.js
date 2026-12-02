class Solution {
    /**
     * @param {string} s
     * @param {string} t
     * @return {boolean}
     */
    isAnagram(s, t) {

        let orderedS = s.split('').sort().join()
        let orderedT = t.split('').sort().join()

        if(orderedS === orderedT){
            return true
        }

        return false

    }
}
