class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        
        map = {}
        # I want to order each string check if its in my map if it is then i push it into an array else i create an array

        for i in range(len(strs)):
            ordered = ''.join(sorted(strs[i]))
            if ordered not in map:
                map[ordered] = []
            map.get(ordered).append(strs[i])

        print(map.values())
        return list(map.values())