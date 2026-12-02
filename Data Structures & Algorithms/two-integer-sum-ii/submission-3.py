class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        #First thing i think of is the hash map BUT they want it in o(1) space
        # Next thing i can think of is maybe having 2 pointers?
        # L and R 
        # This will be o(n**2) time but o(1) space
        
        for left in range(len(numbers)):
            for right in range(left+ 1, len(numbers)):
                if numbers[left] + numbers[right] == target:
                        return [left + 1, right + 1]
        
