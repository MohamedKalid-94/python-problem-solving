"""
Filter Pattern: keep only the items that pass a condition.
    result = []; for item in data: if condition: result.append(item)
Time O(n), space O(n).
"""


def filter_even(numbers):
    result = []
    for number in numbers:
        if number % 2 == 0:
            result.append(number)
    return result


def filter_positive(numbers):
    return [number for number in numbers if number > 0]       # same idea, shorter


def filter_long_names(names, minimum=3):
    return [name for name in names if len(name) >= minimum]


def filter_high_salary(employees, limit):
    return [e for e in employees if e["salary"] > limit]


def filter_active_senior(users, years=5):
    return [u for u in users if u["active"] and u["experience"] >= years]  # two conditions


if __name__ == "__main__":
    assert filter_even([1, 2, 3, 4, 5, 6]) == [2, 4, 6]
    assert filter_positive([-5, 10, -2, 20, 0, 30]) == [10, 20, 30]
    assert filter_long_names(["AI", "Python", "ML", "SQL"]) == ["Python", "SQL"]
    people = [{"name": "John", "salary": 50000}, {"name": "Alice", "salary": 80000}]
    assert filter_high_salary(people, 50000) == [{"name": "Alice", "salary": 80000}]
    users = [
        {"name": "Kalid", "active": True, "experience": 8},
        {"name": "John", "active": False, "experience": 5},
        {"name": "Alice", "active": True, "experience": 3},
    ]
    assert [u["name"] for u in filter_active_senior(users)] == ["Kalid"]
    assert filter_even([]) == []
    print("Filter pattern: all checks passed")