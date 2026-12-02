class Solution:
    def merge(self, nums1: List[int], m: int, nums2: List[int], n: int) -> None:
        """
        Do not return anything, modify nums1 in-place instead.
        """
        # To actually merge we are going to need 2 pointers:
            # We will also need a copy of nums1 to begin to be able to modify the original
            # We will need 2 pointers starting at the beg of both arrays
            # If we want it to be stable we always pull froim the left array
            
        nums3 =  nums1[:m]
        print(nums3)

        l,r = 0 ,0
        currentIndex = 0

        while l < m and r < len(nums2):
            print(nums3[l], nums2[r])
            if nums3[l] <= nums2[r]:
                nums1[currentIndex] = nums3[l]
                currentIndex += 1
                l += 1
            else:
                nums1[currentIndex] = nums2[r]
                currentIndex += 1
                r += 1

        if l < m:
            while l < m:
                nums1[currentIndex] = nums3[l]
                currentIndex += 1
                l += 1
        if r < len(nums2):
            while r < len(nums2):
                nums1[currentIndex] = nums2[r]
                currentIndex += 1
                r += 1

        print(nums1)
