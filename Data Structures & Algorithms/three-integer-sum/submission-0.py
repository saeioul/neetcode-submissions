class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:

        '''
        nums - [ a, b, c , n ] where a < b < c < n

        '''
        # List of lists
        solution = []
        
        # List can be mutated in place
        nums.sort()

        # Main loop - keep both index and value:
        for i, value in enumerate(nums):

            # Having a sorted list, we will never sum zero
            # if the first value is non-negative.
            if value > 0:
                break

            # Defend against duplicates of first member in triplet (i)
            if i > 0 and nums[i - 1] == value:
                continue

            # Having settled with first triplet value, we look for other 2
            l = i + 1
            r = len(nums) - 1
            
            while l < r:
                currentSum = value + nums[l] + nums[r]
                '''
                
                if currentSum == 0:
                    solution.append([value,nums[l],nums[r]])
                    l +=1
                    r -=1
                    while l < r and nums[l + 1] == nums[l]:
                        l += 1
                elif currentSum < 0:
                    l += 1
                else:
                    r -= 1'''
                
                if currentSum > 0:
                    r -= 1
                elif currentSum < 0:
                    l += 1
                else:
                    solution.append([value, nums[l], nums[r]])
                    l += 1
                    r -= 1
                    while l < r and nums[l - 1] == nums[l]:
                        l += 1

        return solution
                



