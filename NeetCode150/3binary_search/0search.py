# https://leetcode.com/problems/binary-search/

# appraoch
# trivial problem, perform search
# using the best for sorted, binary search (splitting in halves)

# time O(logn) | space O(1)
def search(nums, target):
    left, right = 0, len(nums) - 1
    while left <= right:
        mid = (left + right)//2
        # print(mid, nums[mid])
        if nums[mid] == target: return mid
        if nums[mid] < target: left = mid + 1
        else: right = mid - 1
    return -1

# nums = [-1,0,3,5,9,12]
# target = 9
nums = [-1,0,3,5,9,12]
target = 2
print(search(nums, target))
