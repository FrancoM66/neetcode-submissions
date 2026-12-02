class Solution:
    def maxArea(self, heights: List[int]) -> int:
        
        maxArea = 0
        for i in range(len(heights) - 1):
            j = i + 1

            for j in range(len(heights)):
                minimumHeight = min(heights[i], heights[j])
                area = minimumHeight * (j-i)
                maxArea = max(maxArea, area)
        return maxArea