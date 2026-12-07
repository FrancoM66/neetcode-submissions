import heapq

class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:

        combined = []
        
        for point in points:
            distance = point[0] ** 2 + point[1] ** 2
            combined.append([distance, point[0], point[1]])
        
        heapq.heapify(combined)   # ← needed
        
        result = []

        for i in range(0,k):
            distance,x,y = heapq.heappop(combined)
            result.append([x,y])
        
        return result