# https://leetcode.com/problems/kth-largest-element-in-a-stream/

# approach:
# use heap, the default python implementation is min-heap (min on top)
# on each add, first check the length of the heap, if less than k, directly insert to heap
# if more than k, check the top element, if it's smaller than curr, swap out

# __add__
# time O(logk) | space O(k)

# __init__
# time O(nlogk) | space O(k)
import heapq
class KthLargest:

    def __init__(self, k: int, nums: list[int]):
        self.k = k
        self.heap = []
        for num in nums:
            self.add(num)

    def add(self, val: int) -> int:
        if len(self.heap) < self.k:
            heapq.heappush(self.heap, val)
        elif self.heap[0] < val:
            heapq.heappop(self.heap)
            heapq.heappush(self.heap, val)
        return self.heap[0]
