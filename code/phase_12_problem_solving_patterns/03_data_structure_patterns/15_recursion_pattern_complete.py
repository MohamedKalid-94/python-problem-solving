"""
Recursion Pattern: a function calls itself on a smaller input.
Every recursive function needs: 1) a base case (stop)  2) a smaller recursive call.
"""


def countdown(n):
    if n == 0:                             # base case
        return [0]
    return [n] + countdown(n - 1)


def factorial(n):
    if n < 0:
        raise ValueError("n must be 0 or more")
    if n == 0:
        return 1
    return n * factorial(n - 1)


def recursive_sum(n):
    if n == 0:
        return 0
    return n + recursive_sum(n - 1)


def fibonacci(n):                          # O(2^n): the same values are calculated again
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)


def reverse(text):
    if len(text) == 0:
        return text
    return reverse(text[1:]) + text[0]


def count_elements(numbers, index=0):
    if index == len(numbers):
        return 0
    return 1 + count_elements(numbers, index + 1)


def recursive_search(numbers, target, index=0):
    if index == len(numbers):
        return False
    if numbers[index] == target:
        return True
    return recursive_search(numbers, target, index + 1)


def flatten(data):                         # nested lists -> one flat list
    result = []
    for item in data:
        if isinstance(item, list):
            result.extend(flatten(item))
        else:
            result.append(item)
    return result


def subsets(numbers):                      # backtracking: choose, explore, un-choose
    result = []

    def explore(index, current):
        if index == len(numbers):
            result.append(current[:])
            return
        explore(index + 1, current)              # skip this number
        current.append(numbers[index])           # choose it
        explore(index + 1, current)
        current.pop()                            # un-choose (backtrack)

    explore(0, [])
    return result


if __name__ == "__main__":
    assert countdown(3) == [3, 2, 1, 0]
    assert factorial(5) == 120 and factorial(0) == 1
    assert recursive_sum(10) == 55
    assert [fibonacci(i) for i in range(8)] == [0, 1, 1, 2, 3, 5, 8, 13]
    assert reverse("Python") == "nohtyP"
    assert count_elements([10, 20, 30, 40]) == 4
    assert recursive_search([10, 20, 30], 30) is True
    assert recursive_search([10, 20, 30], 99) is False
    nested = ["root", ["chapter1", ["a", "b"]], "end"]
    assert flatten(nested) == ["root", "chapter1", "a", "b", "end"]
    assert sorted(subsets([1, 2, 3])) == [[], [1], [1, 2], [1, 2, 3], [1, 3], [2], [2, 3], [3]]
    assert subsets([]) == [[]]
    print("Recursion pattern: all checks passed")