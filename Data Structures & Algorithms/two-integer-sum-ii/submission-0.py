class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        '''
        Array is already sorted , so we can rely on binary search. If it wasn't 
        we would need to sort with original idx preserved.

        numbers = [ a, b, c, d ]
                    0, ...., n

                    a < b < c < d 
        '''

        left = 0
        right = len(numbers) - 1

        while left < right:
            currentSum = numbers[left] +numbers[right]

            if currentSum == target:
                return [left + 1 , right + 1 ]

            if currentSum < target:
                left += 1
            else:
                right -= 1
                