class Solution:
    def sortArray(self, nums: List[int]) -> List[int]:
        def mergeSort(start, end):

            if (end-start+1) <= 1:
                return

            middle = (start + end) // 2

            mergeSort(start, middle)
            mergeSort(middle + 1, end)

            merge(start, middle, end)

        def merge(start,middle,end):
            #make copies of the array

            left = nums[start:middle+1]
            right = nums[middle+1: end+1]

            currentPos,i,j = start, 0,0

            while i < len(left) and j < len(right):
                if left[i] <= right[j]:
                    nums[currentPos] = left[i]
                    i+=1
                    currentPos += 1
                else:
                    nums[currentPos] = right[j]
                    j+=1
                    currentPos+=1
            
            while i < len(left):
                nums[currentPos] = left[i]
                i+=1
                currentPos+=1
            while j < len(right):
                nums[currentPos] = right[j]
                j+=1
                currentPos+=1

        
        mergeSort(0, len(nums)-1)
        return nums

