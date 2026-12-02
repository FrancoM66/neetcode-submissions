class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        # 1 indexed so we need to +1 when returning i
        # Array is sorted
        # This tells me im likely to use a 2 pointer approach
        # Since its ordered we can check if the sum of l + r is greater or less than target and change L and R accordingly

        l,r = 0, len(numbers) - 1

        while l < r:
            currentSum = numbers[l] + numbers[r]
            if currentSum > target:
                r-=1
            elif currentSum < target:
                l+=1
            elif currentSum == target:
                return [l+1,r+1]
