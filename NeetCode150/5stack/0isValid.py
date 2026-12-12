# https://leetcode.com/problems/valid-parentheses/

# approach:
# first map the corrosponding opening and closing bracket using dict
# have a stack, keep inserting each time an opening bracket is seen
# whenever a closing bracket appears, pop from stack

# time O(n) | space O(n)
def isValid(s):
    find_open_for = {"}":"{", "]":"[", ")":"("}
    stack = []
    for brk in s:
        if brk in find_open_for:
            if not stack or (stack.pop() != find_open_for[brk]): return False
        else: stack.append(brk)
    return len(stack) == 0

# s = "([)]"
# s = "([])"
# s = "()[]{}"
s = "(]"
print(isValid(s))
