class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        mp = defaultdict(int)

        for i in range(len(numbers)):
            difference = target - numbers[i]
            if mp[difference]:
                return [mp[difference], i + 1]
            mp[numbers[i]] = i + 1
        return []
