# https://leetcode.com/problems/min-cost-climbing-stairs/

# for each step keep track of the max cost to reach a position
# time O(n) | space O(1)
def minCostClimbingStairs(cost):
    # cost_from = [0] * len(cost)
    # cost_from[0], cost_from[1] = cost[0], cost[1]
    # for i in range(2, len(cost)):
    #     cost_from[i] = min(cost_from[i-1], cost_from[i-2]) + cost[i]
    # return min(cost_from[-1], cost_from[-2])

    # no space:
    prev_prev, prev = cost[0], cost[1]
    for i in range(2, len(cost)):
        curr = cost[i] + min(prev_prev, prev)
        prev_prev = prev
        prev = curr
    return min(prev, prev_prev)

cost = [1,100,1,1,1,100,1,1,100,1]
print(minCostClimbingStairs(cost))
