class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        '''
        Easiest way to do this is using bucket sort:
        Use an array mapping idx to frequency. Inside each bucket a list with the values with such frequence

        freqs = [ [], [], [], ... []]
                   0,  1, 2,  ... n

        '''

        elemCountMap = {}
        buckets = []

        solution = []

        for i in range(0, len(nums) + 1 ):
            buckets.append([])

        for num in nums:
            if num in elemCountMap:
                elemCountMap[num] +=1
            else:
                elemCountMap[num] = 1

        # Now map values and frequencies:
        for key, value in elemCountMap.items():
            buckets[value].append(key)

        
        # Fill solution array with top kek
        for i in range(len(buckets) -1, 0, -1):
            freqBucket = buckets[i]
            for value in freqBucket:
                solution.append(value)
                if len(solution) == k:
                    return solution

                


        

