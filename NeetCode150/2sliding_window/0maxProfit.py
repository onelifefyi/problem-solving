# https://leetcode.com/problems/best-time-to-buy-and-sell-stock/

# approach
# simplest way is to check all possibilities
# time O(n^2) | space O(1)

# better
# intuition - keeping track of the minimum and maximum so far (respecting time)
# iterate through each day, keep track of max profit by comparing minimum vs todays profit
# update min after calculating profit

# time O(n) | space O(1)
def maxProfit(prices):
    min_price = float('inf')
    max_profit = 0
    for price in prices:
        max_profit = max(max_profit, price - min_price)
        min_price = min(min_price, price)
    return max_profit

# prices = [7,1,5,3,6,4]
prices = [7,6,4,3,1]
print(maxProfit(prices))
