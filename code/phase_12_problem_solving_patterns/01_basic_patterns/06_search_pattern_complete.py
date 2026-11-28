"""
Search Pattern: find the item you need.
Linear search O(n) works on any data. Binary search O(log n) needs sorted data.
"""


def linear_search(items, target):
    for index, item in enumerate(items):
        if item == target:
            return index                    # stop at the first match
    return -1


def find_all_positions(items, target):
    return [index for index, item in enumerate(items) if item == target]


def find_by_id(records, search_id):
    for record in records:
        if record["id"] == search_id:
            return record
    return None


def search_documents(documents, keyword):
    return [d for d in documents if keyword.lower() in d.lower()]


def binary_search(sorted_items, target):
    left, right = 0, len(sorted_items) - 1
    while left <= right:
        middle = (left + right) // 2
        if sorted_items[middle] == target:
            return middle
        elif sorted_items[middle] < target:
            left = middle + 1               # target is in the right half
        else:
            right = middle - 1              # target is in the left half
    return -1


if __name__ == "__main__":
    assert linear_search(["Python", "Java", "AI", "ML"], "AI") == 2
    assert linear_search([1, 2], 9) == -1
    assert find_all_positions([10, 20, 30, 20, 40], 20) == [1, 3]
    staff = [{"id": 1, "name": "Kalid"}, {"id": 2, "name": "John"}]
    assert find_by_id(staff, 2) == {"id": 2, "name": "John"}
    assert find_by_id(staff, 9) is None
    docs = ["Python programming guide", "Generative AI tutorial", "Database concepts"]
    assert search_documents(docs, "ai") == ["Generative AI tutorial"]
    assert binary_search([10, 20, 30, 40, 50, 60], 40) == 3
    assert binary_search([10, 20, 30], 25) == -1
    assert binary_search([], 1) == -1
    print("Search pattern: all checks passed")