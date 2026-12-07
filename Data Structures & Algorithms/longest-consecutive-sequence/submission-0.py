class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        
        numSet = set(nums)
        maxLen = 0

        for number in nums:
            if number -1 not in numSet:
                curLen = 0
                while number + curLen in numSet:
                    curLen += 1
                    
                if curLen >= maxLen:
                    maxLen = curLen

        return maxLen
