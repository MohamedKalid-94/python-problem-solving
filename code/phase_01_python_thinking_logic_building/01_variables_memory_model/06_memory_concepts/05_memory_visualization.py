"""
Topic: Memory Concepts
Concept:Visualize how variables reference objects.
Using id() to see memory identity.
"""

language = "Python"
another_language = language

print("Language:",language)
print("Another Language:",another_language)
print("Memory Identity")
print("language id:", id(language))
print("another_language id:", id(another_language))