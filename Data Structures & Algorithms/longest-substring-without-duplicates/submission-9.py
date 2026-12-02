class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        # if len(s) == 0:
        #     return 0

        left = 0
        longest = 0
        curr_longest = 0
        seen = {}

        for right in range(len(s)):
            if s[right] in seen:
                left = max(left, seen[s[right]] + 1)
            longest =  max(longest, curr_longest)
            seen[s[right]] = right
            curr_longest = right - left + 1
        
        longest =  max(longest, curr_longest)

        return longest
