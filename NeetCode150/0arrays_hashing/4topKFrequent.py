# https://leetcode.com/problems/top-k-frequent-elements/

# approach:
# the simplest (human) approach is to get the freq of all the values
# sort from most frequent to the least frequent
# get the list

# time O(nlogn) | space O(n)

from  collections import defaultdict
def topKFrequent(nums, k):
    freq_dict = defaultdict(int)
    for val in nums:
        freq_dict[val] += 1
    freq_list = sorted(freq_dict.items(), key=lambda x: x[1], reverse=True)
    res = []
    for i in range(k): res.append(freq_list[i][0])
    return res

nums = [1,1,1,2,2,3]
k = 2
print(topKFrequent(nums, k))