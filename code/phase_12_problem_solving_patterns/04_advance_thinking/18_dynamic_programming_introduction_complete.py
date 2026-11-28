"""
Dynamic Programming: solve small problems once, save the answers, reuse them.
Use it when the same sub-problem repeats (like fibonacci).
Memoization = recursion + a cache. Tabulation = a table filled from small to big.
"""


def fib_recursive(n):                      # slow: O(2^n)
    if n <= 1:
        return n
    return fib_recursive(n - 1) + fib_recursive(n - 2)


def fib_memo(n, cache=None):               # fast: O(n)
    if cache is None:
        cache = {}
    if n in cache:
        return cache[n]
    if n <= 1:
        return n
    cache[n] = fib_memo(n - 1, cache) + fib_memo(n - 2, cache)
    return cache[n]


def fib_table(n):                          # O(n), no recursion
    if n < 2:
        return n
    dp = [0] * (n + 1)
    dp[1] = 1
    for i in range(2, n + 1):
        dp[i] = dp[i - 1] + dp[i - 2]
    return dp[n]


def climb_stairs(n):                       # 1 or 2 steps at a time: same shape as fibonacci
    dp = [1] * (n + 1)
    for i in range(2, n + 1):
        dp[i] = dp[i - 1] + dp[i - 2]
    return dp[n]


def max_subarray(numbers):                 # Kadane: best sum of a continuous part
    current = best = numbers[0]
    for number in numbers[1:]:
        current = max(number, current + number)    # extend, or start fresh here
        best = max(best, current)
    return best


def min_coins(coins, amount):              # DP fixes the greedy failure
    dp = [0] + [float("inf")] * amount
    for a in range(1, amount + 1):
        for coin in coins:
            if coin <= a:
                dp[a] = min(dp[a], dp[a - coin] + 1)
    return dp[amount] if dp[amount] != float("inf") else -1


def knapsack(weights, values, capacity):   # 0/1 knapsack: each item once
    dp = [0] * (capacity + 1)
    for weight, value in zip(weights, values):
        for c in range(capacity, weight - 1, -1):  # go backwards so an item is used once
            dp[c] = max(dp[c], dp[c - weight] + value)
    return dp[capacity]


if __name__ == "__main__":
    assert fib_recursive(10) == fib_memo(10) == fib_table(10) == 55
    assert fib_memo(80) == 23416728348467685
    assert fib_table(0) == 0 and fib_table(1) == 1
    assert climb_stairs(5) == 8 and climb_stairs(1) == 1
    assert max_subarray([-2, 1, -3, 4, -1, 2, 1]) == 6
    assert max_subarray([-3, -1, -2]) == -1
    assert min_coins([4, 3, 1], 6) == 2              # greedy gave 3 coins
    assert min_coins([2], 3) == -1
    assert min_coins([1, 5], 0) == 0
    assert knapsack([1, 3, 4, 5], [1, 4, 5, 7], 7) == 9
    assert knapsack([5], [10], 3) == 0
    print("Dynamic programming: all checks passed")