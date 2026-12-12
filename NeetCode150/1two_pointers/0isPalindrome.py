# https://leetcode.com/problems/valid-palindrome/

# approach:
# simplest is to create a new string with all the non-alphanumeric chars removed
# reverse it and compare
# time O(n) two pass | space O(n)

# better
# have two pointers, one at each end
# keep moving left by +1 and right by -1 till they have alhpa num
# compare, if not equal, return False
# at the end return True
# time O(n) | space O(1)
# def isPalindrome(s):
#     left, right = 0, len(s) - 1
#     while left < right:
#         if s[left].isalnum() and s[right].isalnum():
#             if s[left].lower() != s[right].lower(): return False
#             left += 1
#             right -= 1
#         else:
#             if not s[left].isalnum(): left += 1
#             if not s[right].isalnum(): right -= 1
#     return True

# same logic, better implementation
def isPalindrome(s):
    left, right = 0, len(s) - 1
    while left < right:
        if not s[left].isalnum():
            left += 1
            continue
        if not s[right].isalnum():
            right -= 1
            continue
        if s[left].lower() != s[right].lower(): return False
        left += 1
        right -= 1
    return True

s = "A man, a plan, a canal: Panama"
# s = "race a car"
s = " "
print(isPalindrome(s))
