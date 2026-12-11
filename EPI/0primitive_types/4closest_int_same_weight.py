# finding the closed int with same weight (same num of set bits)

# approach
# intuition - the closest number would involve changing the bits of lower significance
# the correct approach is, try to find a bit that's not equivalent to least significant bit,
# and swap it with the previous bit

# ahh, not that deep - just swap the least significant non matching bits

# time O(1), bit length for int is limited | space O(1), nothing extra
def closest_int_same_bit_count(x):
    for i in range(64-1):
        if ((x>>i) & 1) != ((x>>(i+1) & 1)):
            x = x ^ ((1 << i) | (1 << (i+1)))
            return x
    return -1

print(closest_int_same_bit_count(6))

