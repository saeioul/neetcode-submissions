class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        
        '''
        Representation first:
        nums = [-1,0,1,2,-1,-4]

        Easier if ordered. We don't need to care about the indices being preserved.
        With this assumption holding, we can traverse the whole list and couple the
        traversal with another 2 pointers to complete the sum.
        '''

        # Response is a list of lists.
        solution = []

        # Sorting will help. At this point problem is bound by O(n log(n))
        nums.sort()
        
        # Start with a regular loop over the now ordered list.
        for i, num in enumerate(nums):

            # If we want to sum 0, we need our starting number to be less than 0.
            # Since our list is ordered, we will never sum 0 if this doesn't hold
            if num > 0:
                break

            # First duplicate defense: We could be moving to a repeated number, if so skip.
            if i > 0 and nums[i - 1] == nums[i]:
                continue

            # At this point we have our first triplet candidate. We will search for the other 2
            l = i + 1
            r = len(nums) - 1

            while l < r:
                currentSum = num + nums[l] + nums[r]
                # A solution is found!
                if currentSum == 0:
                    solution.append([num, nums[l], nums[r]])
                    # Do not forget to update counters
                    l += 1
                    r -= 1
                    while l < r and nums[l - 1] == nums[l]:
                        l += 1
                elif currentSum < 0:
                    l += 1
                else:
                    r -=1


        return solution