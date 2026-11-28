"""
Transform Pattern: turn every item into a new form (same number of items out).
    result = []; for item in data: result.append(operation(item))
Time O(n), space O(n).
"""


def double_all(numbers):
    result = []
    for number in numbers:
        result.append(number * 2)
    return result


def to_upper(names):
    return [name.upper() for name in names]


def to_users(people):                       # dictionary -> new dictionary
    return [{"username": p["name"].lower(), "is_adult": p["age"] >= 18} for p in people]


def discounted_prices(products, percent):
    return [
        {"product_name": p["name"], "discount_price": round(p["price"] * (1 - percent / 100), 2)}
        for p in products
    ]


def make_usernames(api_users):
    return [u["first_name"] + "_" + u["last_name"] for u in api_users]


def squares_with_map(numbers):
    return list(map(lambda x: x * x, numbers))


if __name__ == "__main__":
    assert double_all([1, 2, 3]) == [2, 4, 6]
    assert to_upper(["kalid", "ai"]) == ["KALID", "AI"]
    assert to_users([{"name": "Kalid", "age": 30}, {"name": "Tim", "age": 12}]) == [
        {"username": "kalid", "is_adult": True},
        {"username": "tim", "is_adult": False},
    ]
    assert discounted_prices([{"name": "Laptop", "price": 50000}], 10) == [
        {"product_name": "Laptop", "discount_price": 45000.0}
    ]
    assert make_usernames([{"first_name": "John", "last_name": "Smith"}]) == ["John_Smith"]
    assert squares_with_map([1, 2, 3, 4]) == [1, 4, 9, 16]
    assert double_all([]) == []
    print("Transform pattern: all checks passed")