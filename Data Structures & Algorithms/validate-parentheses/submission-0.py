class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        closingSet = {")":"(", "]":"[", "}":"{"}

        for char in s:
            # The character is a closing type of char
            if char in closingSet:
                # Stack must be non-empty and the top of the
                # stack must match the opening char
                if stack and stack[-1] == closingSet[char]:
                    stack.pop()
                else:
                    return False
            else:
                stack.append(char)

        if not stack:
            return True

        return False