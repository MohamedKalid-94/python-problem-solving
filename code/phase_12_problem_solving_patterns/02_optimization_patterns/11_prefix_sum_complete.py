"""
Prefix Sum Pattern: prefix[i] = sum of the first i items.
Build once in O(n), then any range sum is O(1): prefix[right + 1] - prefix[left].
"""


def build_prefix(numbers):
    prefix = [0]                                  # prefix[0] = 0 makes the formula work
    total = 0
    for number in numbers:
        total += number
        prefix.append(total)
    return prefix


def range_sum(prefix, left, right):               # inclusive: items left..right
    return prefix[right + 1] - prefix[left]


def count_subarrays_with_sum(numbers, target):    # prefix sum + hash map, O(n)
    count = prefix_sum = 0
    seen = {0: 1}                                 # how many times each prefix sum appeared
    for number in numbers:
        prefix_sum += number
        count += seen.get(prefix_sum - target, 0)
        seen[prefix_sum] = seen.get(prefix_sum, 0) + 1
    return count


def apply_range_updates(size, updates):           # difference array: add to ranges in O(1)
    diff = [0] * (size + 1)
    for left, right, value in updates:
        diff[left] += value
        diff[right + 1] -= value
    result, running = [], 0
    for i in range(size):
        running += diff[i]                        # prefix sum of the differences
        result.append(running)
    return result


if __name__ == "__main__":
    prefix = build_prefix([10, 20, 30, 40])
    assert prefix == [0, 10, 30, 60, 100]
    assert range_sum(prefix, 1, 2) == 50
    assert range_sum(prefix, 0, 3) == 100
    assert build_prefix([]) == [0]
    assert count_subarrays_with_sum([1, 2, 3, 4, 5], 9) == 2
    assert count_subarrays_with_sum([1, -1, 1], 1) == 3
    assert count_subarrays_with_sum([], 0) == 0
    assert apply_range_updates(5, [(1, 3, 2), (2, 4, 3)]) == [0, 2, 5, 5, 3]
    print("Prefix sum pattern: all checks passed")