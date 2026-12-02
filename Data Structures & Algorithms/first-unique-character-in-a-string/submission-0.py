class Solution:
    def firstUniqChar(self, s: str) -> int:
        map = {}
        for char in s:
            if char not in map:
                map[char] = 1
            else:
                map[char] += 1
        
        for i, char in enumerate(s):
            if map[char] == 1:
                return i
        
        return -1