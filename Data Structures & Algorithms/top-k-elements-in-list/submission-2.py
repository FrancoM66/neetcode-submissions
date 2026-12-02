class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        map = {}

        for i in range(len(nums)):
            if(nums[i] not in map):
                map[nums[i]] = 1
            else:
                total = map[nums[i]]
                map[nums[i]] = total + 1
        
        topK = sorted(map, key=map.get, reverse=True)
        return(topK[:k])
        