class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        map = Counter(nums)

        topK = sorted(map, key=map.get, reverse=True)

        return topK[:k]