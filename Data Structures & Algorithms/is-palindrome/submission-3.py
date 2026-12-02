class Solution:
    def isPalindrome(self, s: str) -> bool:
        cleanedString = []

        for c in s:
            print(c)
            if c.isalnum():
                cleanedString.append(c.lower())

        print(cleanedString)
        i , j = 0, len(cleanedString) -1

        while i < j:
            if cleanedString[i] != cleanedString[j]:
                return False
            i+=1
            j-=1
        return True