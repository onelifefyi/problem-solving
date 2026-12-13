# https://leetcode.com/problems/group-anagrams/

# appraoch
# sort the string, keep storing the original string in a dict, with key as sorted string (tuple since sorted() returns iterable)
# time O(n.xlogx) where x is avg word size | space O(n)

from collections import defaultdict
def groupAnagrams(strs):
    ana_dict = defaultdict(list)
    for word in strs:
        ana_dict[tuple(sorted(word))].append(word)
    return list(ana_dict.values())

strs = ["eat","tea","tan","ate","nat","bat"]
print(groupAnagrams(strs))
