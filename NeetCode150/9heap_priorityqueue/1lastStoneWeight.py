# https://leetcode.com/problems/last-stone-weight/

# approach:
# just follow the procedure
# use heapq (max-heap using -ve 1 multiplication)

# time O(nlogn) | space O(n)
import heapq
def lastStoneWeight(stones):
    stones = [stone * -1 for stone in stones]
    heapq.heapify(stones) # O(n)
    while len(stones) > 1:
        s1 = heapq.heappop(stones)
        s2 = heapq.heappop(stones)
        if s1 != s2:
            heapq.heappush(stones, s1 - s2)
    if stones: return -1 * stones[0]
    return 0

# stones = [2,7,4,1,8,1]
stones = [1]
print(lastStoneWeight(stones))
