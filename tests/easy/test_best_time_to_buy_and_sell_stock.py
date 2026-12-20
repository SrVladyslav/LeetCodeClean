import pytest

from easy.best_time_to_buy_and_sell_stock import max_profit, max_profit_2


@pytest.mark.parametrize("solution", [max_profit, max_profit_2])
@pytest.mark.parametrize(
    ("prices", "expected"),
    [
        ([7, 1, 5, 3, 6, 4], 5),
        ([7, 6, 4, 3, 1], 0),
    ],
)
def test_max_profit(solution, prices, expected):
    assert solution(prices=prices) == expected
