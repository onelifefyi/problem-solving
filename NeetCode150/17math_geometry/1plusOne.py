# https://leetcode.com/problems/plus-one/

# approach
# straight forward
# keep track of carry

# time O(n) | space O(1)
def plusOne(digits):
    carry = 1
    index = len(digits) - 1
    while index >= 0:
        if digits[index] == 9 and carry: digits[index] = 0
        elif carry:
            digits[index] += 1
            carry = 0
        index -= 1
    if carry:
        digits = [1] + digits
    return digits



# digits = [9,9,9,9]
# digits = [4,3,2,1]
digits = [0]
print(plusOne(digits))
