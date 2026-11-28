"""
Running Total Pattern: keep the result so far while moving through the data.
Time O(n), space O(n) for the list of results.
"""


def running_total(numbers):
    total, result = 0, []
    for number in numbers:
        total += number
        result.append(total)                 # save the total after every item
    return result


def running_average(numbers):
    total, result = 0, []
    for count, number in enumerate(numbers, 1):
        total += number
        result.append(total / count)
    return result


def running_max(numbers):
    result = []
    for number in numbers:
        if not result or number > result[-1]:
            result.append(number)
        else:
            result.append(result[-1])        # the maximum did not change
    return result


def running_count(events, target):
    count, result = 0, []
    for event in events:
        if event == target:
            count += 1
        result.append(count)
    return result


if __name__ == "__main__":
    assert running_total([10, 20, 30, 40]) == [10, 30, 60, 100]
    assert running_total([5000, -1000, 2000, -500]) == [5000, 4000, 6000, 5500]  # balance
    assert running_total([]) == []
    assert running_average([80, 90, 70, 100]) == [80, 85, 80, 85]
    assert running_max([30, 32, 31, 35, 33]) == [30, 32, 32, 35, 35]
    assert running_count(["login", "logout", "login", "login"], "login") == [1, 1, 2, 3]
    print("Running total pattern: all checks passed")