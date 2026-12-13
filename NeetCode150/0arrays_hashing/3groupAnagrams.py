# https://leetcode.com/problems/group-anagrams/

# appraoch
# sort the string, keep storing the original string in a dict, with key as sorted string (tuple since sorted() returns iterable)
# time O(n.xlogx) where x is avg word size | space O(n*x)

# from collections import defaultdict
# def groupAnagrams(strs):
#     ana_dict = defaultdict(list)
#     for word in strs:
#         ana_dict[tuple(sorted(word))].append(word)
#     return list(ana_dict.values())

# better
# using 26 char array instead of sorting
# time O(n.x) where x is avg word length | space O(n*x)
from collections import defaultdict
def groupAnagrams(strs):
    ana_dict = defaultdict(list)
    for word in strs:
        word_freq = [0] * 26
        for ch in word:
            word_freq[ord(ch) - ord('a')] += 1
        ana_dict[tuple(word_freq)].append(word)
    return list(ana_dict.values())

strs = ["eat","tea","tan","ate","nat","bat"]
print(groupAnagrams(strs))
