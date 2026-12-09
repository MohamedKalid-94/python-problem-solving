"""
Topic: Object Identity
Concept:Same object vs different objects.
"""

numbers_1 = [10, 20]
numbers_2 = numbers_1

print("numbers_1 id:",id(numbers_1))
print("numbers_2 id:",id(numbers_2))
print("Same Object?", numbers_1 is numbers_2)