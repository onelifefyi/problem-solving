# https://leetcode.com/problems/reverse-bits/

# approach:
# given 32 bits signed integer
# so for 32 turns, get the last bit, put it on new one, then shift by one
# right for original, left for new

# time O(1) | space O(1)
def reverseBits(n):
    res = 0
    for i in range(32):
        res = res << 1
        res = res | (n & 1)
        n = n >> 1
    return res

n = 2147483644
print(reverseBits(n))
