# given 64 bit integer, reverse the bits

# approach
# simplest, keep checking last bit, and build a new int in reverse order
# time O(1) limited bits | space O(1), 64 bit int

# better?
# it does exist, where we store precomputed reverse of each 16 bit combination
# and keep reversing 16 bit at a time

# implementing standard one
def reverse_bits(x):
    res = 0
    while x:
        res = res << 1
        res = res | (x & 1)
        x = x >> 1
    return res

print(reverse_bits(16))
print(reverse_bits(15))
