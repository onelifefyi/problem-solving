# Counting the number of set bits

# Approach:
# We can get if a bit is set or not by performing bitwise AND with last bit, then keep shifting right by one
# Time O(x) where x is number of bits | Space O(1)

def count_bits(x):
    res = 0
    while x:
        res += x & 1
        x = x >> 1
    return res

print(count_bits(15))
