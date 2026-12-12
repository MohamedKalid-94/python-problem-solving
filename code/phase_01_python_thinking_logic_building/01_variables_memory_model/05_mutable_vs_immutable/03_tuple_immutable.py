"""
Topic: Mutable vs Immutable
Concept:Tuple values cannot be changed after creation.
Immutable Object:Tuple
"""

coordinates = (10, 20)
print("Original Tuple",coordinates)

# Tuples cannot be changed, so this line raises an error
try:
    coordinates[0] = 50
except TypeError as error:
    print("Error:", error)