class Solution:
    def isPalindrome(self, s: str) -> bool:
        clean = ''.join(c for c in s if c.isalnum()).lower()

        forwards = 0
        backwards = len(clean) - 1
        while forwards < backwards:
            if clean[forwards] != clean[backwards]:
                return False
            forwards += 1
            backwards -= 1
           
        return True