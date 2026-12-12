# https://leetcode.com/problems/missing-number/

# approach:
# add it all together
# substract from the sum till n numbers

# time O(n) | space O(1)
def missingNumber(nums):
    total = 0
    for i, num in enumerate(nums):
        total -= num
        total += i
    total += len(nums)
    return total

nums = [9,6,4,2,3,5,7,0,1]
print(missingNumber(nums))
