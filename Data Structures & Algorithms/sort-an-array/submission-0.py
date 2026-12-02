class Solution:
    def sortArray(self, nums: List[int]) -> List[int]:
        #So when we see nlogn complexity we know we are doing merge sort
        #We need to write the merge sort function first

        def mergeSort(start,end):
            #base case for merge sort
            #if the start  + end + 1 <= 1
            if (end - start + 1) <= 1:
                return

            #we need to find the middle of the array
            middle = (start + end) // 2

            mergeSort(start, middle)
            mergeSort(middle + 1, end)

            mergeArr(start,middle,end)

            return

        def mergeArr(start,middle,end):
            #Need copies of the left and right halves
            left = nums[start:middle + 1]
            right = nums[middle + 1: end+ 1]
            currentPos, j , k = start, 0, 0
            
            while j < len(left) and k < len(right):
                if left[j] < right[k]:
                    nums[currentPos] = left[j]
                    j+=1
                else:
                    nums[currentPos] = right[k]
                    k+=1
                currentPos += 1
            
            while j < len(left):
                nums[currentPos] = left[j]
                j+= 1
                currentPos+=1
            while k < len(right):
                nums[currentPos] = right[k]
                k+=1
                currentPos+=1

        mergeSort(0,len(nums) - 1)
        return nums



