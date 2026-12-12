# https://leetcode.com/problems/number-of-1-bits/

# approach
# simplest is to keep & with 1 and repeat till number is 0

# better
# performing bitwise AND with the num and (num-1), makes the last set bit as 0
# time O(k) where k is num of set bits | space O(1)

def hammingWeight(n):
    res = 0
    while n:
        res += 1
        n = n & (n-1)
    return res
