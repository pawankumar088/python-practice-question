"""
Question 5: Calculate Area of Circle
Write a Python program to calculate the area of a circle given its radius.

Answer and Explanation:
We use the formula: Area = π × r², where π ≈ 3.14159
"""

import math

# Solution 1: Using math.pi
def circle_area_math(radius):
    return math.pi * radius ** 2

# Solution 2: Using approximate value of pi
def circle_area_approx(radius):
    pi = 3.14159
    return pi * radius * radius

# Solution 3: Using pow() function
def circle_area_pow(radius):
    return math.pi * pow(radius, 2)

# Test the functions
radius = 5
print(f"Radius: {radius}")
print(f"Area (math.pi): {circle_area_math(radius):.2f}")
print(f"Area (approx): {circle_area_approx(radius):.2f}")
print(f"Area (pow): {circle_area_pow(radius):.2f}")

# Interactive version
# radius = float(input("Enter radius: "))
# area = math.pi * radius ** 2
# print(f"Area of circle: {area:.2f}")

"""
Explanation:
- import math provides access to mathematical functions and constants
- math.pi gives the precise value of π
- ** operator performs exponentiation (radius ** 2 = radius²)
- pow(base, exponent) is an alternative to ** operator
- :.2f formats float to 2 decimal places
- float() converts string input to floating-point number
- Functions can be reused with different parameters
"""

