# https://docs.google.com/spreadsheets/d/1vWBC4QCLSYsChvphQmnGougwgO6tDK4iDoqDwbYPxN0/edit?gid=1286075898#gid=1286075898

# approach:
# each step can be either 1 or 2 steps
# can start building from that

# recursive approach:
# for step n, total is total ways for (n-1) and total ways for (n-2)
# TLE

# def climbStairs(n):
#     if n == 1: return 1
#     if n == 2: return 2
#     return climbStairs(n-1) + climbStairs(n-2)

# this isn't the most efficient with recursive depth
# another way is to keep building over an array

# def climbStairs(n):
#     arr = [0] * n
#     arr[0] = 1
#     arr[1] = 2
#     for i in range(2, n):
#         arr[i] = arr[i-1] + arr[i-2]
#     return arr[-1]

# best approach requires just variables, as we don't need the entire history
# time O(n) | space O(1)
def climbStairs(n):
    if n <= 2:
        return n
    prev, prev_prev = 2, 1
    for i in range(2, n):
        curr = prev + prev_prev
        prev_prev = prev
        prev = curr
    return prev

n = 3
print(climbStairs(n))
