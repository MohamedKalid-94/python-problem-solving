"""
Divide and Conquer: 1) split the problem  2) solve each half  3) combine the answers.
Merge sort O(n log n). Quick sort O(n log n) on average, O(n^2) on the worst case.
"""


def binary_search(numbers, target, left=0, right=None):
    if right is None:
        right = len(numbers) - 1
    if left > right:
        return -1
    middle = (left + right) // 2
    if numbers[middle] == target:
        return middle
    elif numbers[middle] < target:
        return binary_search(numbers, target, middle + 1, right)
    return binary_search(numbers, target, left, middle - 1)


def merge(left, right):
    result = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:            # <= keeps equal items in their original order
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    result.extend(left[i:])
    result.extend(right[j:])
    return result


def merge_sort(data):
    if len(data) <= 1:                     # base case
        return data
    middle = len(data) // 2
    return merge(merge_sort(data[:middle]), merge_sort(data[middle:]))


def quick_sort(data):
    if len(data) <= 1:
        return data
    pivot = data[0]
    smaller = [x for x in data[1:] if x <= pivot]
    greater = [x for x in data[1:] if x > pivot]
    return quick_sort(smaller) + [pivot] + quick_sort(greater)


def find_max(numbers, left=0, right=None):
    if right is None:
        right = len(numbers) - 1
    if left == right:
        return numbers[left]
    middle = (left + right) // 2
    return max(find_max(numbers, left, middle), find_max(numbers, middle + 1, right))


if __name__ == "__main__":
    assert binary_search([10, 20, 30, 40, 50], 40) == 3
    assert binary_search([10, 20], 5) == -1
    assert merge_sort([38, 27, 43, 3, 9]) == [3, 9, 27, 38, 43]
    assert merge_sort([]) == [] and merge_sort([1]) == [1]
    assert quick_sort([5, 3, 8, 1, 2]) == [1, 2, 3, 5, 8]
    assert quick_sort([2, 2, 1, 1]) == [1, 1, 2, 2]
    assert find_max([10, 50, 30, 90, 20]) == 90
    # merge is stable: equal keys keep their order
    assert merge([(1, "L")], [(1, "R")]) == [(1, "L"), (1, "R")]
    print("Divide and conquer: all checks passed")