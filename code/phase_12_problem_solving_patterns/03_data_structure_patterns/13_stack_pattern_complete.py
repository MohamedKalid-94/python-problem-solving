"""
Stack Pattern: last in, first out (LIFO). In Python a list: append() = push, pop() = pop.
Use it for reversing, matching brackets, undo, and "next bigger item" problems.
"""


def reverse_string(text):
    stack = list(text)                     # push every character
    result = ""
    while stack:
        result += stack.pop()              # pop them back in reverse order
    return result


def is_balanced(expression):
    stack = []
    pairs = {")": "(", "]": "[", "}": "{"}
    for char in expression:
        if char in "([{":
            stack.append(char)
        elif char in ")]}":
            if not stack or stack.pop() != pairs[char]:
                return False               # closing bracket with no matching opener
    return not stack                       # leftover openers mean not balanced


def next_greater(numbers):                 # monotonic stack: stack keeps indexes
    result = [-1] * len(numbers)
    stack = []
    for i, number in enumerate(numbers):
        while stack and numbers[stack[-1]] < number:
            result[stack.pop()] = number   # number is the next greater for that index
        stack.append(i)
    return result


def undo_last(actions):
    if not actions:
        return None, actions
    return actions[-1], actions[:-1]       # the last action is undone first


if __name__ == "__main__":
    assert reverse_string("Python") == "nohtyP"
    assert reverse_string("") == ""
    assert is_balanced("(a+b)*(c+d)") is True
    assert is_balanced("{[()]}") is True
    assert is_balanced("(]") is False
    assert is_balanced("(()") is False
    assert is_balanced(")(") is False
    assert next_greater([2, 1, 5, 3, 4]) == [5, 5, -1, 4, -1]
    assert next_greater([]) == []
    assert undo_last(["Write", "Save"]) == ("Save", ["Write"])
    print("Stack pattern: all checks passed")