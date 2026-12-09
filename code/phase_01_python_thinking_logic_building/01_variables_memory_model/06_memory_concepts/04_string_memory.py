"""
Topic: Memory Concepts
Concept:Strings are immutable objects.
Changing a string creates a new object.
"""

name = "Python"
new_name = name
print("Before Change:",name,new_name)

new_name = "Python Programming"
print("After Change:",name,new_name)