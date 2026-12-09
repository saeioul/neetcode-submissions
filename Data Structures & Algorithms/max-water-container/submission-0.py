class Solution:
    def maxArea(self, heights: List[int]) -> int:
        '''
        Can also be solved with 2 pointers in O(n).
        Key is moving the smallest height (between bar heigh) to the next position
        '''

        maxA = 0
        l = 0
        r = len(heights) - 1

        while l < r :
            usableHeight = min(heights[l], heights[r])
            width = r - l
            currA = usableHeight * width

            maxA = max(currA, maxA)

            # Now we update our pointer.
            if heights[l] < heights[r]:
                l += 1
            else:
                r -= 1

        return maxA