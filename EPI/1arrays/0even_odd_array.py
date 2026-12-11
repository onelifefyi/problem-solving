# Partition given array that even and odd values are seperated

# approach
# have two pointers, left for odd, and right for even at each end

# time O(n) | space O(1)
def even_odd(a):
    left, right = 0, len(a) - 1
    while left < right:
        if a[left] % 2 == 0:
            a[left], a[right] = a[right], a[left]
            right -= 1
        else: left += 1
    return a

a = [1, 21, 22, 6, 5, 7, 9, 4, 3, 10]
print(even_odd(a))
