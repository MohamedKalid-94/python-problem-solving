"""
Counter Pattern: add 1 each time something appears (or a condition is true).
Time O(n), space O(k) for k different items.
"""


def count_even(numbers):
    count = 0
    for number in numbers:
        if number % 2 == 0:                    # count only when the condition is true
            count += 1
    return count


def count_frequency(items):
    counter = {}
    for item in items:
        counter[item] = counter.get(item, 0) + 1    # get(): 0 if not seen yet
    return counter


def find_duplicates(items):
    counter = count_frequency(items)
    return [item for item, count in counter.items() if count > 1]


def most_frequent(items):
    best_item, best_count = None, 0
    for item, count in count_frequency(items).items():
        if count > best_count:
            best_item, best_count = item, count
    return best_item, best_count


if __name__ == "__main__":
    assert count_even([10, 25, 40, 55, 70]) == 3
    assert count_even([]) == 0
    assert count_frequency([10, 20, 10, 30, 20, 10]) == {10: 3, 20: 2, 30: 1}
    assert count_frequency("hello") == {"h": 1, "e": 1, "l": 2, "o": 1}
    assert find_duplicates([1, 2, 3, 2, 4, 5, 1]) == [1, 2]
    assert find_duplicates([1, 2, 3]) == []
    assert most_frequent(["Python", "AI", "Python", "ML"]) == ("Python", 2)
    assert most_frequent([]) == (None, 0)
    print("Counter pattern: all checks passed")