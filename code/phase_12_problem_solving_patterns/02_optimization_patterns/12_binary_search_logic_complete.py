"""
Binary Search: sorted data, throw away half of the range every step.
Time O(log n), space O(1) (the recursive version uses O(log n) stack).
"""


def binary_search(numbers, target):
    left, right = 0, len(numbers) - 1
    while left <= right:
        middle = (left + right) // 2
        if numbers[middle] == target:
            return middle
        elif numbers[middle] < target:
            left = middle + 1
        else:
            right = middle - 1
    return -1


def binary_search_recursive(numbers, target, left=0, right=None):
    if right is None:
        right = len(numbers) - 1
    if left > right:
        return -1
    middle = (left + right) // 2
    if numbers[middle] == target:
        return middle
    elif numbers[middle] < target:
        return binary_search_recursive(numbers, target, middle + 1, right)
    return binary_search_recursive(numbers, target, left, middle - 1)


def first_occurrence(numbers, target):
    left, right, result = 0, len(numbers) - 1, -1
    while left <= right:
        middle = (left + right) // 2
        if numbers[middle] == target:
            result = middle
            right = middle - 1                 # found one, keep looking LEFT
        elif numbers[middle] < target:
            left = middle + 1
        else:
            right = middle - 1
    return result


def last_occurrence(numbers, target):
    left, right, result = 0, len(numbers) - 1, -1
    while left <= right:
        middle = (left + right) // 2
        if numbers[middle] == target:
            result = middle
            left = middle + 1                  # found one, keep looking RIGHT
        elif numbers[middle] < target:
            left = middle + 1
        else:
            right = middle - 1
    return result


def insert_position(numbers, target):
    left, right = 0, len(numbers) - 1
    while left <= right:
        middle = (left + right) // 2
        if numbers[middle] == target:
            return middle
        elif numbers[middle] < target:
            left = middle + 1
        else:
            right = middle - 1
    return left                                # where it would go to stay sorted


def int_sqrt(n):                               # binary search on the ANSWER, not on a list
    left, right, answer = 0, n, 0
    while left <= right:
        middle = (left + right) // 2
        if middle * middle <= n:
            answer = middle                    # possible answer, try a bigger one
            left = middle + 1
        else:
            right = middle - 1
    return answer


if __name__ == "__main__":
    data = [10, 20, 30, 40, 50, 60]
    assert binary_search(data, 40) == 3
    assert binary_search(data, 35) == -1
    assert binary_search([], 1) == -1
    assert binary_search_recursive([5, 10, 15, 20, 25], 20) == 3
    assert binary_search_recursive([5, 10], 7) == -1
    assert first_occurrence([1, 2, 2, 2, 3, 4], 2) == 1
    assert last_occurrence([1, 2, 2, 2, 3, 4], 2) == 3
    assert first_occurrence([1, 2, 3], 9) == -1
    assert insert_position([10, 20, 30, 50], 40) == 3
    assert insert_position([10, 20, 30, 50], 5) == 0
    assert insert_position([10, 20, 30, 50], 99) == 4
    assert [int_sqrt(n) for n in (0, 1, 16, 17, 99)] == [0, 1, 4, 4, 9]
    print("Binary search: all checks passed")