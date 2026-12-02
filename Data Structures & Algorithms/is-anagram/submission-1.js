class Solution {
    /**
     * @param {string} s
     * @param {string} t
     * @return {boolean}
     */
    isAnagram(s, t) {

        let sChars = Array.from(s).sort()
        let tChars = Array.from(t).sort()

        if (sChars.length != tChars.length) return false

        for (let i = 0; i<= sChars.length - 1; i++){
            if(sChars[i] != tChars[i]){
                return false
            }
        }
        return true

    }
}
