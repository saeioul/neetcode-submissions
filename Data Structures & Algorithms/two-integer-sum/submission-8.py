class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        '''
        For this problem, we can leverage the fact that in an ordered List
        we always grow the sum when moving from left to right and we shrink
        when moving from right to left.
        '''

        # Representation first:
        # [ (num, idx), (num, idx) ....]

        sortedArray = []
        for i in range(0, len(nums)):
            sortedArray.append([nums[i], i])

        sortedArray.sort()

        i = 0
        j = len(nums) - 1

        while i < j:
            if sortedArray[i][0] + sortedArray[j][0] == target:
                return [min(sortedArray[i][1], sortedArray[j][1]),
                        max(sortedArray[i][1], sortedArray[j][1])]

            if sortedArray[i][0] + sortedArray[j][0] < target:
                i += 1
            
            else:
                j -= 1

        return []


        

        