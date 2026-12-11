# https://leetcode.com/problems/contains-duplicate/

# approach:
# simplest is to compare each element with other
# time O(n^2) | space O(1)

# better:
# use set, keep inserting, if exists, return true
# time O(n) | space O(n)
def containsDuplicate(nums):
    unique = set()
    for num in nums:
        if num in unique: return True
        unique.add(num)
    return False

nums = [1,1,1,3,3,4,3,2,4,2]
print(containsDuplicate(nums))
