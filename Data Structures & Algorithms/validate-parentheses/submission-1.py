class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        matching = {")": "(", "]": "[", "}": "{"}

        for b in s:
            if b in matching:
                if stack and stack[-1] == matching[b]:
                    stack.pop()
                else:
                    return False
            else:
                stack.append(b)
        if stack:
            return False
        return True     