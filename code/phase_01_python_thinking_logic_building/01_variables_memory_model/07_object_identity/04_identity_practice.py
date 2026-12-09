"""
Topic: Object Identity
Concept:Observe identity changes.
"""

value = 100
print("Initial Value:",value)
print("ID:",id(value))


value = 200
print("New Value:",value)
print("New ID:",id(value))