"""
Question 6: Swap Two Variables
Write a Python program to swap the values of two variables.

Answer and Explanation:
We can swap variables using a temporary variable or Python's tuple unpacking.
"""

# Solution 1: Using temporary variable
def swap_with_temp(a, b):
    temp = a
    a = b
    b = temp
    return a, b

# Solution 2: Using tuple unpacking (Pythonic way)
def swap_pythonic(a, b):
    a, b = b, a
    return a, b

# Solution 3: Using arithmetic operations
def swap_arithmetic(a, b):
    a = a + b
    b = a - b
    a = a - b
    return a, b

# Test all solutions
x, y = 10, 20
print(f"Original: x = {x}, y = {y}")

# Method 1
x1, y1 = swap_with_temp(x, y)
print(f"After swap (temp): x = {x1}, y = {y1}")

# Method 2
x2, y2 = swap_pythonic(x, y)
print(f"After swap (pythonic): x = {x2}, y = {y2}")

# Method 3
x3, y3 = swap_arithmetic(x, y)
print(f"After swap (arithmetic): x = {x3}, y = {y3}")

"""
Explanation:
- Variables store references to values in memory
- Tuple unpacking (a, b = b, a) is the most Pythonic way to swap
- Temporary variables help preserve values during swapping
- Arithmetic swapping works but can cause overflow with large numbers
- Functions can return multiple values as tuples
- Python's tuple unpacking makes swapping elegant and readable
"""

