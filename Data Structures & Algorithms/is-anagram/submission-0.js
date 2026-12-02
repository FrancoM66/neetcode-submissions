class Solution {
    /**
     * @param {string} s
     * @param {string} t
     * @return {boolean}
     */
    isAnagram(s, t) {
        if(s.length != t.length){
            return false
        }

        let sChars = Array.from(s).sort()
        let tChars = Array.from(t).sort()
        
        for(let i = 0; i <= sChars.length -1; i++){
            if(sChars[i] != tChars[i]){
                return false
            }

        }

        return true
    }
}
