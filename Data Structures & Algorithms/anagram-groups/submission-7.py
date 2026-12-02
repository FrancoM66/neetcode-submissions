class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        #init hash
        #iterate through string
        #order the string

        map = {}

        for i in range(len(strs)):
            ordered = "".join(sorted(strs[i]))
            if ordered in map:
                map[ordered].append(strs[i])
            else:
                map[ordered] = [strs[i]]
        
        return list(map.values())