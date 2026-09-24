# https://leetcode.com/problems/top-k-frequent-elements/

# Approach:
# The simplest approach that I can think of is to get frequency of all the numbers
# Sort it by descending order, then return the first k elements.
# Time O(nlogn) | Space O(n)

# Better:
# We'll need two data structures
# First, a hashmap to keep track of running frequency
# Each time a new element is encountered, check the top of the heap (min)
# Compare the frequency, if the new element frequency exceeds, the previous min
# Pop that, and push the new one
# But, now, I'm thinking of a potential issue
# The heap stores based on frequency, not the key
# Any way to use tuple, and use a specific element from tuple for heap?
# Ah.. this wouldn't work

# Let's just build the freq first, then fill the heap with tuple (freq, num)
# Finally, returning the top k frequent by heappop
# But building the heap is going to take nlogn, losing the efficiency

# Maybe, I can first get the freq dict prepared of key: freq, val: digit O(n), 
# then start from len(arr) freq, check if exists, then check len(arr) - 1 and so on
# repeat until k elements found
# Time O(n) | Space O(n)

from collections import defaultdict
def topKFrequent(nums, k):
    freq_dict = defaultdict(int)
    for num in nums:
        freq_dict[num] += 1
    freq = defaultdict(list)
    for num, f in freq_dict.items():
        freq[f].append(num)
    res = []
    start = len(nums)
    while len(res) < k:
        if start in freq:
            for num in freq[start]: res.append(num)
        start -= 1
    return res

# nums = [1,2,1,2,1,2,3,1,3,2]
# k = 2
# nums = [1,2,1,2,1,2,3,1,3,2]
# k = 2
nums = [1]
k = 1
print(topKFrequent(nums, k))
