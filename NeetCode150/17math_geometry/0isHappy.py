# https://leetcode.com/problems/happy-number/

# approach:
# just following the process
# time O(?) idk how many iterations it might take
# space O(?) idk how many values to be added to visited
# actually time O(logn) cos depends on num of digits, and no other var cos
# space O(1), the 4 digits max has an upper bound 9999

# helper - get squared sum
def getSquaredSum(x):
    res = 0
    while x:
        res += (x % 10) ** 2
        x = x // 10
    return res

# keep track of visited nums using set to prevent inf loop
def isHappy(n):
    visited = set()
    while n != 1:
        if n in visited: return False
        visited.add(n)
        n = getSquaredSum(n)
    return True

n = 2
print(isHappy(n))
