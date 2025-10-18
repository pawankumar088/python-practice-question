"""
Question 4: Find Maximum of Two Numbers
Write a Python program to find the maximum of two numbers.

Answer and Explanation:
We can use conditional statements or built-in functions to find the maximum.
"""

# Solution 1: Using if-else
def max_of_two(num1, num2):
    if num1 > num2:
        return num1
    else:
        return num2

# Solution 2: Using built-in max() function
def max_of_two_builtin(num1, num2):
    return max(num1, num2)

# Solution 3: Using ternary operator
def max_of_two_ternary(num1, num2):
    return num1 if num1 > num2 else num2

# Test all solutions
a, b = 15, 25
print(f"Numbers: {a}, {b}")
print(f"Maximum (if-else): {max_of_two(a, b)}")
print(f"Maximum (built-in): {max_of_two_builtin(a, b)}")
print(f"Maximum (ternary): {max_of_two_ternary(a, b)}")

"""
Explanation:
- Comparison operators (>, <, ==, !=) return True or False
- if-else statements execute different code based on conditions
- max() is a built-in function that returns the largest value
- Ternary operator provides a concise way to write simple if-else statements
- Functions can have parameters and return values
- Multiple solutions demonstrate different programming approaches
"""

