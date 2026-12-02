class Solution:
    def customSortString(self, order: str, s: str) -> str:
        #we want to assign all of the characters in ordered a rank
        #Then order string s by the rank

       rank = {c:i for i, c in enumerate(order)}

       return "".join(sorted(s, key=lambda i: rank.get(i, 26)))