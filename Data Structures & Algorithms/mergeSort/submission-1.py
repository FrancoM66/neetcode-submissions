# Definition for a pair.
# class Pair:
#     def __init__(self, key: int, value: str):
#         self.key = key
#         self.value = value
class Solution:
    def mergeSort(self, pairs: List[Pair]) -> List[Pair]:
    

        def mergePair(start, end):

            if (end - start + 1) <= 1:
                return
            
            middle = (start + end) // 2

            mergePair(start , middle)
            mergePair(middle+1, end)

            merge(start,end,middle)

        def merge(start,end,middle):

            #Make copies opf the left and right pos

            left = pairs[start:middle+1]
            right = pairs[middle+1: end+1]

            currentPos, i, j = start,0,0

            while i < len(left) and j < len(right):
                if left[i].key <= right[j].key:
                    pairs[currentPos] = left[i]
                    i+= 1
                    currentPos += 1
                else:
                    pairs[currentPos] = right[j]
                    j += 1
                    currentPos += 1
            
            while i < len(left):
                pairs[currentPos] = left[i]
                i+= 1
                currentPos += 1
            while j < len(right):
                pairs[currentPos] = right[j]
                j+= 1
                currentPos += 1



    
        mergePair(0, len(pairs)-1)
        return pairs
