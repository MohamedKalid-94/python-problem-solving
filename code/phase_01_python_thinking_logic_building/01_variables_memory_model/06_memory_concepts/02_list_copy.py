"""
Topic: Memory Concepts
Concept:Copy creates a separate object in memory.
"""

original_list = [10, 20, 30]
copied_list = original_list.copy()
print("Original List:",original_list)
print("Copied List:",copied_list)

copied_list.append(40)
print("After Modification")
print("Original List:",original_list)
print("Copied List:",copied_list)