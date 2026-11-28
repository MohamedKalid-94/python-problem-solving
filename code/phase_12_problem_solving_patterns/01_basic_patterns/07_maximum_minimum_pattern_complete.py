"""
Maximum / Minimum Pattern: start with the first item, compare the rest, keep the best.
Time O(n), space O(1).
"""


def find_max(numbers):
    if not numbers:
        return None
    maximum = numbers[0]
    for number in numbers:
        if number > maximum:
            maximum = number
    return maximum


def find_min(numbers):
    if not numbers:
        return None
    minimum = numbers[0]
    for number in numbers:
        if number < minimum:
            minimum = number
    return minimum


def max_index(numbers):
    index = 0
    for i in range(len(numbers)):
        if numbers[i] > numbers[index]:
            index = i                        # track WHERE the maximum is
    return index


def second_max(numbers):                     # a repeated maximum counts twice
    first = second = float("-inf")
    for number in numbers:
        if number > first:
            second, first = first, number    # old first becomes second
        elif number > second:
            second = number
    return None if second == float("-inf") else second


def max_by_key(records, key):
    best = records[0]
    for record in records:
        if record[key] > best[key]:
            best = record
    return best


def max_even(numbers):
    best = None
    for number in numbers:
        if number % 2 == 0 and (best is None or number > best):
            best = number                    # maximum with a condition
    return best


if __name__ == "__main__":
    assert find_max([10, 50, 20, 80, 30]) == 80
    assert find_min([45, 12, 78, 5, 30]) == 5
    assert find_max([-5, -2, -9]) == -2
    assert find_max([]) is None
    assert max_index([70, 85, 95, 60]) == 2
    assert second_max([10, 50, 30, 40, 80]) == 50
    assert second_max([7]) is None
    people = [{"name": "John", "salary": 50000}, {"name": "Alice", "salary": 80000}]
    assert max_by_key(people, "salary")["name"] == "Alice"
    assert max_even([5, 20, 35, 50, 70]) == 70
    assert max_even([1, 3]) is None
    print("Max/Min pattern: all checks passed")