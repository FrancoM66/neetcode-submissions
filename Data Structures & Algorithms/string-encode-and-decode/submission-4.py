class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded = ''
        for s in strs:
            encoded += str(len(s)) + '%' + s

        return encoded

            

    def decode(self, s: str) -> List[str]:
        output = []
        i = 0

        while i < len(s):
            j = s.find('%', i)             # find the #
            length = int(s[i:j])            # get the length
            output.append(s[j+1:j+1+length])   # get the word
            i = j + 1 + length   
        return output
            