# swap the ith and jth bit of the given 64bit integer

# approach
# find the ith and jth bit, using mask? let's see, then swap
# to get the ith bit, we can perform bitwise & with 1 on the ith position
# so, if i == 4 & x is the number, we perform x & (1 << i) to get if it's set or not
# do the same for jth bit
# compare to see if swap is required (if not equal)

# Time O(1) | Space O(1)
def swap_bits(x, i, j):
    ith_bit_set = (x & (1 << i)) != 0
    jth_bit_set = (x & (1 << j)) != 0

    # can do the below by creating mask as well
    # mask = (1 << i) | (1 << j)
    # then xor with mask 
    # x = x ^ mask
    if ith_bit_set != jth_bit_set:
        x = x ^ (1 << i)
        x = x ^ (1 << j)
    return x

print(swap_bits(73, 1, 6))
