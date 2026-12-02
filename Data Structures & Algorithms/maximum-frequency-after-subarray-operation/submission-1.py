class Solution:
    def maxFrequency(self, nums: List[int], k: int) -> int:
        starting_frequency = nums.count(k)
        max_dups = 0

        #ALWAYS CHECK YOUR CONTRAINTS
        for target_value in range(1,51):
            #we need to check if the starting value is already K
            if target_value == k:
                continue
            #Kadans algo
            current_freq = 0
            current_max = 0

            for num in nums:
                # print(num)
                if num == target_value:
                    current_freq += 1
                elif num == k:
                    current_freq -= 1
                
                current_freq = max(current_freq, 0)
                current_max = max(current_max, current_freq)
            max_dups = max(max_dups, current_max)
        return max_dups + starting_frequency