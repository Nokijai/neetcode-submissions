class Solution:
    def isValid(self, s: str) -> bool:
        if len(s) == 1:
            return False
        bracket = {
            '{' : '}',
            '[' : ']',
            '(' : ')'
        }
        parent_stack = []
        for c in s:
            if c in bracket:
                parent_stack.append(c)
                continue
            if not parent_stack:
                return False

            if bracket[parent_stack[-1]] != c:
                return False
            else:
                parent_stack.pop()
                continue

        if len(parent_stack) != 0:
            return False
        return True