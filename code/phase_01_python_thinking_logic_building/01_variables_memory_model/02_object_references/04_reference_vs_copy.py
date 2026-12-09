"""
Topic: Object References
Concept:Reference vs Copy.
"""

original_list = [10, 20, 30]
reference_list = original_list
copy_list = original_list.copy()
reference_list.append(40)

print("Original List:",original_list)
print("Reference List:",reference_list)
print("Copy List:",copy_list)