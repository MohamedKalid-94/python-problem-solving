"""
Sliding Window Pattern: move a window over the data.
Add the new item on the right, remove the old item on the left (never re-add all).
Time O(n), space O(1) (O(k) for the unique-substring set).
"""


def max_window_sum(numbers, k):
    if not 0 < k <= len(numbers):
        raise ValueError("k must be between 1 and len(numbers)")
    window = sum(numbers[:k])
    best = window
    for i in range(k, len(numbers)):
        window += numbers[i] - numbers[i - k]      # slide: add new, drop old
        best = max(best, window)
    return best


def max_average(numbers, k):
    return max_window_sum(numbers, k) / k


def moving_average(values, k):
    if not 0 < k <= len(values):
        raise ValueError("k must be between 1 and len(values)")
    window = sum(values[:k])
    result = [window / k]
    for i in range(k, len(values)):
        window += values[i] - values[i - k]
        result.append(window / k)
    return result


def longest_unique_substring(text):            # window that grows and shrinks
    window = set()
    left = best = 0
    for right in range(len(text)):
        while text[right] in window:               # shrink until no duplicate
            window.remove(text[left])
            left += 1
        window.add(text[right])
        best = max(best, right - left + 1)
    return best


def shortest_subarray_with_sum(numbers, target):   # positive numbers only
    left = total = 0
    best = float("inf")
    for right in range(len(numbers)):
        total += numbers[right]
        while total >= target:                     # shrink while the window is big enough
            best = min(best, right - left + 1)
            total -= numbers[left]
            left += 1
    return 0 if best == float("inf") else best


if __name__ == "__main__":
    assert max_window_sum([1, 2, 3, 4, 5], 3) == 12
    assert max_window_sum([-1, -2, -3], 2) == -3
    assert max_average([80, 90, 70, 100, 95], 3) == 265 / 3
    averages = moving_average([100, 120, 150, 200, 180], 3)
    assert [round(x, 2) for x in averages] == [123.33, 156.67, 176.67]
    assert longest_unique_substring("abcabcbb") == 3
    assert longest_unique_substring("") == 0
    assert longest_unique_substring("bbbb") == 1
    assert shortest_subarray_with_sum([2, 3, 1, 2, 4, 3], 7) == 2
    assert shortest_subarray_with_sum([1, 1], 5) == 0
    try:
        max_window_sum([1, 2], 5)
    except ValueError:
        pass
    else:
        raise AssertionError("k > len should raise")
    print("Sliding window pattern: all checks passed")