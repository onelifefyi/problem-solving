# reverse the given int (should work for -ve values as well)

# approach
# classic loop with mod
# time O(k), where k is num of digits | space O(1)

def reverse(x):
    res = 0
    # is_neg = True if x < 0 else False
    is_neg = x < 0
    if is_neg: x = x * -1
    while x:
        res *= 10
        res += x % 10
        x = x//10
    return res * -1 if is_neg else res

print(reverse(-123))
