
"""
=========================================================
Phase 15 - Interview-Level Python
11 Coding Patterns

Concepts Covered:

1. Accumulator Pattern
2. Counter Pattern
3. Frequency Pattern
4. Two Pointer Pattern
5. Sliding Window Pattern

=========================================================
"""


# ---------------------------------------------------------
# 1. Accumulator Pattern
# ---------------------------------------------------------

def accumulator_pattern(nums):
    """
    Calculate the sum of all numbers using an accumulator.
    """
    total = 0

    for n in nums:
        total += n

    return total


# ---------------------------------------------------------
# 2. Counter Pattern
# ---------------------------------------------------------

def counter_pattern(nums):
    """
    Count the number of positive numbers.
    """
    count = 0

    for n in nums:
        if n > 0:
            count += 1

    return count


# ---------------------------------------------------------
# 3. Frequency Pattern
# ---------------------------------------------------------

def frequency_pattern(nums):
    """
    Count the frequency of each number using a dictionary.
    """
    result = {}

    for n in nums:
        result[n] = result.get(n, 0) + 1

    return result


# ---------------------------------------------------------
# 4. Two Pointer Pattern
# ---------------------------------------------------------

def two_pointer(nums, target):
    """
    Find two numbers whose sum equals the target.

    Important:
    The input list must be sorted.

    Returns:
        List containing the two indices if found.
        Empty list if no pair exists.
    """
    left = 0
    right = len(nums) - 1

    while left < right:
        total = nums[left] + nums[right]

        if total == target:
            return [left, right]

        if total < target:
            left += 1
        else:
            right -= 1

    return []


# ---------------------------------------------------------
# 5. Sliding Window Pattern
# ---------------------------------------------------------

def sliding_window(nums, k):
    """
    Find the maximum sum of k consecutive numbers.

    Uses a sliding window to avoid recalculating
    the sum of every window from scratch.
    """
    if k <= 0 or k > len(nums):
        raise ValueError(
            "k must be between 1 and the list length"
        )

    window = sum(nums[:k])
    best = window

    for i in range(k, len(nums)):
        window += nums[i] - nums[i - k]
        best = max(best, window)

    return best


# ---------------------------------------------------------
# Main Function
# ---------------------------------------------------------

def main():
    print("Accumulator:", accumulator_pattern([1, 2, 3]))

    print("Counter:", counter_pattern([1, -2, 3, 0]))

    print("Frequency:", frequency_pattern([1, 1, 2]))

    print("Two Pointer:", two_pointer([1, 2, 3, 4], 5))

    print("Sliding Window:", sliding_window([1, 2, 3, 4, 5], 3))


# ---------------------------------------------------------
# Script Execution
# ---------------------------------------------------------

if __name__ == "__main__":
    main()
