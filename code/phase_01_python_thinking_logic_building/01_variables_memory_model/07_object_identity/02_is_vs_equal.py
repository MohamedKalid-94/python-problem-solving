"""
Topic: Object Identity
Concept:== checks values.
is checks memory identity.
"""

list_1 = [1, 2, 3]
list_2 = [1, 2, 3]

print("Value Comparison:",list_1 == list_2)
print("Identity Comparison:",list_1 is list_2)