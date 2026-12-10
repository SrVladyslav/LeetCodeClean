"""
[DATA STRUCTURE]: Monotonic stack.

[APPROACH]: The first approach is an ascendent monotonic stack, since we want
to get ascending prices so to get more profit. The main approach is to build the stack and calculate
the profit from the first and las elements of the stack, since all are ordered.
The other approach is just to try mimic this with variables, but this requires
to see that this is possible. Remember the idea of monotonick stack in order to use it.

[TEXT]: You are given an array prices where prices[i] is the price of a given stock on the ith day.
You want to maximize your profit by choosing a single day to buy one stock and choosing a different day in the future to sell that stock.
Return the maximum profit you can achieve from this transaction. If you cannot achieve any profit, return 0.

Input: prices = [7,1,5,3,6,4]
Output: 5
"""


def max_profit(prices: list[int]) -> int:
    if not prices:
        return 0

    if not (1 <= len(prices) <= 10**5):
        return 0

    max_profit: int = -float("inf")
    # Should be ascending order
    monotonic_stack: list[int] = []

    for idx, price in enumerate(prices):
        # Delete all the bigger numbers to the current price, so when added, it will be in ascendent order
        while monotonic_stack and prices[monotonic_stack[-1]] > price:
            monotonic_stack.pop()

        # Now just add the new value index there maintaining the order.
        monotonic_stack.append(idx)

        # Update of course the max profit
        max_profit = max(
            max_profit, prices[monotonic_stack[-1]] - prices[monotonic_stack[0]]
        )

    return max_profit


def max_profit_2(prices: list[int]) -> int:
    min_price: int = float("inf")
    max_profit: int = -float("inf")

    for price in prices:
        if min_price > price:
            min_price = price

        curr_profit = price - min_price
        if curr_profit > max_profit:
            max_profit = curr_profit
    return max_profit


assert max_profit(prices=[7, 1, 5, 3, 6, 4]) == 5
assert max_profit(prices=[7, 6, 4, 3, 1]) == 0

assert max_profit_2(prices=[7, 1, 5, 3, 6, 4]) == 5
assert max_profit_2(prices=[7, 6, 4, 3, 1]) == 0
print("TESTS PASSED!")
