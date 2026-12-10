class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        '''
        Representation first: Product of all elements but ith 
        can leverage the pre/post product properties.

        product = [a, b, c, d ..., n]
                   0
        preProd = [1, a, b, c, d ..., n]
                      1
        posProd = [a, b, c, d,..., n -1, 1]
                      1

        product[0a] = preProd[1] * posProd[1]

        '''

        # Initialize pre/post computed arrays to
        # hold the identity property for multiplication.
        preProd = [0] * len(nums) 
        posProd = [0] * len(nums) 
        theProd = [0] * len(nums)

        preProd[0]  = 1
        posProd[-1] = 1

        # Need to start on step away from the array edge:
        for i in range(1, len(nums)):
            preProd[i] = preProd[i - 1] * nums[i - 1]

        for i in range(len(nums)-2, -1, -1):
            posProd[i] = posProd[i + 1] * nums[i + 1]

        # Final product:
        for i in range(0, len(nums)):
            theProd[i] = preProd[i] * posProd[i]

        return theProd

