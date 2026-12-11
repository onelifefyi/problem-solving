# https://leetcode.com/problems/valid-anagram/

# approach:
# simplest is to sort both strings and compare
# time O(nlogn) | space O(1)

# better:
# the given constraing states that the chars will be lower english chars
# we can use an array of size 26 to keep track of freq of each char
# insert for first string, remove for second string

# if non-zero at the end (sum), then it's not anagram
# this won't work, because it might have +1 somewhere -1 somewhere else, resulting in sum as 0
# reiterate to check if non zero

# time O(n) | space O(1)
def isAnagram(s, t):
    if len(s) != len(t): return False
    freq = [0] * 26
    for i in range(len(s)):
        pos = ord(s[i]) - ord('a')
        freq[pos] += 1
        pos = ord(t[i]) - ord('a')
        freq[pos] -= 1
    for _ in freq:
        if _ != 0: return False
    return True


s = "rat"
t = "car"
print(isAnagram(s, t))
