# https://leetcode.com/problems/two-sum/

# approach:
# simplest way is to check all possible combination
# time O(n^2) | space O(1)

# better:
# use hash table to keep track of index
# we know that to reach target from curr, we need target-curr
# so use target-curr as key, and store the index of curr as value
# whenever visiting a new item check if it's value matches the key
# if so, return curr index and value at hasmap curr

# time O(n) | space O(n)
def twoSum(nums, target):
    index_map = {}
    for index, num in enumerate(nums):
        if num in index_map: return [index, index_map[num]]
        index_map[target-num] = index
    return -1


# nums = [2,7,11,15]
# target = 9
nums = [3,2,4]
target = 6
print(twoSum(nums, target))
