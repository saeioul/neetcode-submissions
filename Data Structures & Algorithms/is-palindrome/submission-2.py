class Solution:
    def isPalindrome(self, s: str) -> bool:
        '''
        Can be done with 2 pointers. Representation:

        string = [ w, a, s, i, t, ... a, s, a, w, ?]
                   * ->                     <- *
        '''

        # Any string with len = 1 is a palindrome
        if len(s) == 1:
            return True

        # Starting point
        left = 0

        # Lets clean the non - alphanumeric characters.
        clean = []
        for char in s:
            if char.isalnum():
                clean.append(char)

        right = len(clean) -1 
  
        while left <= right:

            #Also uper/lower acase needs to be considered
            if clean[left].upper() != clean[right].upper():
                return False

            left  += 1
            right -= 1 

        return True