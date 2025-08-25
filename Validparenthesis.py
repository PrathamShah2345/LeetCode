class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        match = {')': '(', ']': '[', '}': '{'}
        
        for c in s:
            if c in "([{":
                stack.append(c)
            else:
                if not stack or stack[-1] != match[c]:
                    return False
                stack.pop()
        
        return not stack


if __name__ == "__main__":
    sol = Solution()
    tests = ["()", "()[]{}", "(]", "([)]", "{[]}", "((("]

    for s in tests:
        print(f"{s} -> {'Valid' if sol.isValid(s) else 'Invalid'}")
