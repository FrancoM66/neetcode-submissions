class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        #Common way to solve anagram is to order the strings and check equality.
        #We might want to initialize a hashmap 
        #go through every index in the strs array
        # check if the ordered version of that string is in our map.
        # if it is we append else we create the key value pair

        groups = collections.defaultdict(list)

        for string in strs:
            print(''.join(sorted(string)))
            groups[''.join(sorted(string))].append(string)

        return list(groups.values())
