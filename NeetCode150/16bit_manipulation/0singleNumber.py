# https://leetcode.com/problems/single-number/

# we can utilize the XOR property, that for a num x, x XOR x, returns 0
# so perform XOR on each number and return the remaining number

# time O(n) | space O(1)
def singleNumber(nums):
    res = 0
    for num in nums: res ^= num
    return res

nums = [4,1,2,1,2]
print(singleNumber(nums))
