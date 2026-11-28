"""
Problem solving steps:  1) understand the input and output  2) try a small example
3) pick the pattern  4) write the simple version  5) check edge cases (empty, one item)
6) state the time and space complexity.
Each function below is one real-world problem solved with one pattern.
"""

from collections import deque


def find_duplicates(numbers):                      # frequency map
    frequency = {}
    for number in numbers:
        frequency[number] = frequency.get(number, 0) + 1
    return [n for n, count in frequency.items() if count > 1]


def count_logs(logs):                              # counter
    count = {}
    for log in logs:
        count[log] = count.get(log, 0) + 1
    return count


def max_transaction(transactions):                 # maximum
    maximum = transactions[0]
    for amount in transactions:
        if amount > maximum:
            maximum = amount
    return maximum


def two_sum(numbers, target):                      # hash map: O(n)
    seen = {}
    for index, value in enumerate(numbers):
        if target - value in seen:
            return seen[target - value], index
        seen[value] = index
    return None


def average_response_times(times, window):         # sliding window
    current = sum(times[:window])
    result = [current / window]
    for i in range(window, len(times)):
        current += times[i] - times[i - window]
        result.append(current / window)
    return result


def browser_back(history):                         # stack
    if not history:
        return None, history
    return history[-1], history[:-1]


def run_tasks(tasks):                              # queue
    queue, done = deque(tasks), []
    while queue:
        done.append(queue.popleft())
    return done


def search_documents(documents, keyword):          # linear search
    return [d for d in documents if keyword in d]


if __name__ == "__main__":
    assert find_duplicates([10, 20, 30, 20, 40, 10]) == [10, 20]
    logs = ["ERROR", "INFO", "ERROR", "WARNING", "ERROR"]
    assert count_logs(logs) == {"ERROR": 3, "INFO": 1, "WARNING": 1}
    assert max_transaction([1200, 5000, 2300, 9000, 4500]) == 9000
    assert two_sum([2, 7, 11, 15], 9) == (0, 1)
    assert two_sum([3, 3], 6) == (0, 1)
    assert two_sum([1, 2], 10) is None
    assert average_response_times([100, 120, 150, 200, 180], 3) == [370 / 3, 470 / 3, 530 / 3]
    assert browser_back(["google.com", "github.com"]) == ("github.com", ["google.com"])
    assert browser_back([]) == (None, [])
    assert run_tasks(["Resume", "Report", "Email"]) == ["Resume", "Report", "Email"]
    assert search_documents(["python ai", "machine learning", "python programming"], "python") == [
        "python ai", "python programming"]
    print("Real-world problems: all checks passed")