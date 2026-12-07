class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        for bracket in s:
            if bracket == '(' or bracket == '[' or bracket == '{':
                stack.append(bracket)
            elif (
                not stack
                or
                bracket == ')' and stack[-1] != '('
                or
                bracket == ']' and stack[-1] != '['
                or
                bracket == '}' and stack[-1] != '{'
            ):
                return False
            else:
                stack.pop()
        return not stack