class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        '''
        Representation first: this problem can be seen as a gap-aware pass on a collection of numbers
        A gap is found whenever the +1 sequence is broken, which also means some number does not have a
        previous element. We can leverage that condition.

        nums = [2,20,4,10,3,4,5]

                2,3,4,5
                20
                10

        '''

        # Let's first remove duplicates.
        setOfNumbers = set(nums)
        longestSeq   = 0

        # A single pass should do i
        for num in setOfNumbers:

            # Finding our sequence start
            if not num -1 in setOfNumbers:
                currSeqLen = 1
                while num + currSeqLen in setOfNumbers:
                    currSeqLen += 1

                longestSeq = max(currSeqLen, longestSeq)

        return longestSeq
