class Solution:
    def isPalindrome(self, s: str) -> bool:
        '''
        What complicates the palindrome test is the corner cases:
        Caring only about alphanumeric ones.
        '''

        l = 0
        r = len(s) -1 

        while l < r:

            while l < r and (not s[l].isalnum()):
               
                l +=1

            while l < r and (not s[r].isalnum()):
                r -= 1

            # This is the core of the palindrome check. Careful with case insensitive
            if s[l].lower() != s[r].lower():
                print(f"Failed check: {s[l]} - {s[r]}")
                return False

            # Do not forget to update counters
            l += 1
            r -= 1
            

        # If we survived the loop, then it is a palindrome.
        return True