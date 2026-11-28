"""
Greedy Pattern: at every step take the best choice right now, never look back.
Fast and simple, but only correct when the problem allows it (see the coin example).
"""


def coin_change_greedy(coins, amount):
    result = []
    for coin in sorted(coins, reverse=True):       # biggest coin first
        while amount >= coin:
            result.append(coin)
            amount -= coin
    return result if amount == 0 else None


def select_activities(activities):                 # activities are (start, end)
    activities = sorted(activities, key=lambda a: a[1])    # earliest END first
    selected, last_end = [], float("-inf")
    for start, end in activities:
        if start >= last_end:                      # starts after the last chosen one ended
            selected.append((start, end))
            last_end = end
    return selected


def max_profit(prices):                            # buy and sell as many times as you like
    profit = 0
    for i in range(1, len(prices)):
        if prices[i] > prices[i - 1]:
            profit += prices[i] - prices[i - 1]    # take every rise
    return profit


def top_documents(documents, k):
    best_first = sorted(documents, key=lambda d: d["score"], reverse=True)
    return best_first[:k]


if __name__ == "__main__":
    assert coin_change_greedy([25, 10, 5, 1], 63) == [25, 25, 10, 1, 1, 1]
    assert coin_change_greedy([5, 10, 20, 50], 65) == [50, 10, 5]
    assert coin_change_greedy([5], 3) is None
    # Greedy can FAIL: the best answer for 6 is [3, 3] (2 coins), greedy gives 3 coins.
    assert coin_change_greedy([4, 3, 1], 6) == [4, 1, 1]
    meetings = [(1, 4), (2, 5), (3, 6), (5, 7)]
    assert select_activities(meetings) == [(1, 4), (5, 7)]
    assert select_activities([(1, 3), (2, 5), (4, 6), (7, 8)]) == [(1, 3), (4, 6), (7, 8)]
    assert select_activities([]) == []
    assert max_profit([100, 180, 260, 310, 40, 535]) == 705
    assert max_profit([5, 4, 3]) == 0
    docs = [
        {"name": "d1", "score": 0.95},
        {"name": "d2", "score": 0.8},
        {"name": "d3", "score": 0.7},
    ]
    assert [d["name"] for d in top_documents(docs, 2)] == ["d1", "d2"]
    print("Greedy pattern: all checks passed")