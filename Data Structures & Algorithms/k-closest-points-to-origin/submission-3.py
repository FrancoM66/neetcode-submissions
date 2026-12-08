import heapq
class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        
        distanceArray = []

        for x,y in points:
            distance = (x ** 2) + (y ** 2)
            distanceArray.append([distance, x, y])
        
        heapq.heapify(distanceArray)

        #knowing that the shortest distance is now always the first item in the array we can heappop and get K shortest

        result = []
        for i in range(0, k):
            distance, x, y  = heapq.heappop(distanceArray)
            result.append([x,y])

        return result