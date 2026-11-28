"""
Accumulator Pattern: start a result variable, update it for every item, return it.
Time O(n), space O(1) (O(n) when the result is a list or string).
"""


def total(numbers):
    result = 0                       # start value for a sum
    for number in numbers:
        result += number
    return result


def product(numbers):
    result = 1                       # start value for a product
    for number in numbers:
        result *= number
    return result


def join_words(words):
    sentence = ""
    for word in words:
        sentence += word + " "
    return sentence.strip()


def squares(numbers):
    result = []                      # a list can be an accumulator too
    for number in numbers:
        result.append(number * number)
    return result


def sum_even(numbers):
    result = 0
    for number in numbers:
        if number % 2 == 0:          # conditional accumulation
            result += number
    return result


def average(numbers):
    result, count = 0, 0             # two accumulators
    for number in numbers:
        result += number
        count += 1
    return result / count if count else None


if __name__ == "__main__":
    assert total([10, 20, 30, 40]) == 100
    assert total([]) == 0
    assert product([2, 3, 4]) == 24
    assert join_words(["Python", "is", "powerful"]) == "Python is powerful"
    assert squares([1, 2, 3]) == [1, 4, 9]
    assert sum_even([10, 15, 20, 25, 30]) == 60
    assert average([80, 90, 70, 85]) == 81.25
    assert average([]) is None
    print("Accumulator pattern: all checks passed")