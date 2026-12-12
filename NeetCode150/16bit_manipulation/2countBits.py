# https://leetcode.com/problems/counting-bits/

# approach:
# have to utilize the fact that after every power of two, the numbers repeat
# meaning:
# 0, 1,
# 10, 11, (repeats above line + 1)
# 100, 101, 110, 111 (repeats above 2 lines + 1)
# def countBits(n):
#     res = [0] * (n + 1)
#     res[0], res[1] = 0, 1
#     index = 2
#     multiplier = 1
#     while True:
#         for i in range(2**multiplier):
#             index = index + i
#             if index > n: return res
#             res[index] = 1 + res[i]
#         multiplier += 1
# n = 8
# print(countBits(n))

# took a lot of tweaking
# create the algo before you start
# good problem!!

# time O(n) | space O(n)
def countBits(n):
    if n == 0: return [0]
    res = [0] * (n + 1)
    res[0], res[1] = 0, 1
    index = 2
    multiplier = 1
    while True:
        for i in range(2**multiplier):
            # print(res, index, i)
            if index > n: return res
            res[index] = 1 + res[i]
            index += 1
        multiplier += 1

n = 10
print(countBits(n))
