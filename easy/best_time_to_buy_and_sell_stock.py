"""
[DATA STRUCTURE]: Monotonic stack.

[APPROACH]: Sort the array, then use two pointers.

[TEXT]:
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
