"""
Topic: Dynamic Typing
Concept:Convert one data type into another.
Real-World Example:Converting user data for calculations.
"""

number_text = "100"
print("Before Conversion")
print("-----------------")
print(number_text,type(number_text))

number = int(number_text)
print("After Conversion")
print("----------------")
print(number,type(number))

result = number + 50
print("Calculation Result")
print("------------------")
print(result)