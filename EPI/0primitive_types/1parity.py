# find parity of a given number
# parity - 1 if number of set bits is odd, 0 otherwise

# approach:
#
# to remove the last set bit, we can perform and operation with the number itself - 1
# eg, 13 is 1101, remove last set bit by & with 13-1 = 12 -> 1101 & 1100 = 1100
# eg, 16 is 10000, 16 & (16-1) -> 10000 & 01111 = 00000

# time O(x) where x is # set bits | space O(1)

def parity(x):
    par = False
    while x:
        x = x & (x-1)
        par = not par
    return int(par)

print(parity(16))
