class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        close_to_open = {']': '[', '}': '{', ')': '('}

        if len(s) % 2 == 1:
            return False

        for p in s:
            if p in close_to_open:
                if stack and stack[-1] == close_to_open[p]:
                    stack.pop()
                else:
                    return False
            else:
                stack.append(p)

        return not stack


