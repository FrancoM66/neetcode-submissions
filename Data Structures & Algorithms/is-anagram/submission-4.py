class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        sChars = ''.join(sorted(s))
        tChars = ''.join(sorted(t))

        if len(sChars) != len(tChars):
            return False

        for i in range(len(sChars)):
            if sChars[i] != tChars[i]:
                return False
        return True