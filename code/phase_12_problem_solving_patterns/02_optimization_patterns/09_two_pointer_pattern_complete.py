"""
Two Pointer Pattern: two indexes move through the data, so no nested loop is needed.
Needs sorted data for the "sum" problems. Time O(n), space O(1).
"""


def reverse_in_place(numbers):
    left, right = 0, len(numbers) - 1
    while left < right:
        numbers[left], numbers[right] = numbers[right], numbers[left]
        left += 1
        right -= 1
    return numbers


def is_palindrome(text):
    left, right = 0, len(text) - 1
    while left < right:
        if text[left] != text[right]:
            return False
        left += 1
        right -= 1
    return True


def pair_sum_sorted(numbers, target):
    left, right = 0, len(numbers) - 1
    while left < right:
        current = numbers[left] + numbers[right]
        if current == target:
            return left, right
        elif current < target:
            left += 1                      # need a bigger sum
        else:
            right -= 1                     # need a smaller sum
    return None


def remove_duplicates_sorted(numbers):     # slow = last unique, fast = scanner
    if not numbers:
        return 0
    slow = 0
    for fast in range(1, len(numbers)):
        if numbers[fast] != numbers[slow]:
            slow += 1
            numbers[slow] = numbers[fast]
    return slow + 1                        # new length; numbers[:length] are unique


def move_zeros(numbers):
    position = 0
    for number in numbers:
        if number != 0:
            numbers[position] = number     # write non-zeros to the front
            position += 1
    while position < len(numbers):
        numbers[position] = 0              # fill the rest with zeros
        position += 1
    return numbers


def intersection_sorted(a, b):
    i = j = 0
    result = []
    while i < len(a) and j < len(b):
        if a[i] == b[j]:
            result.append(a[i])
            i += 1
            j += 1
        elif a[i] < b[j]:
            i += 1
        else:
            j += 1
    return result


def middle_index(values):                  # fast moves 2 steps, slow moves 1
    if not values:
        return None
    slow = fast = 0
    while fast + 1 < len(values):
        slow += 1
        fast += 2
    return slow


if __name__ == "__main__":
    assert reverse_in_place([1, 2, 3, 4, 5]) == [5, 4, 3, 2, 1]
    assert is_palindrome("madam") is True
    assert is_palindrome("abca") is False
    assert pair_sum_sorted([1, 2, 3, 4, 6], 6) == (1, 3)
    assert pair_sum_sorted([1, 2, 3], 10) is None
    data = [1, 1, 2, 2, 3]
    length = remove_duplicates_sorted(data)
    assert length == 3 and data[:length] == [1, 2, 3]
    assert remove_duplicates_sorted([]) == 0
    assert move_zeros([0, 1, 0, 3, 12]) == [1, 3, 12, 0, 0]
    assert intersection_sorted([1, 2, 4, 6], [2, 3, 4, 7]) == [2, 4]
    assert middle_index([1, 2, 3, 4, 5]) == 2
    assert middle_index([1, 2, 3, 4]) == 2
    print("Two pointer pattern: all checks passed")