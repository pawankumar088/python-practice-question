"""
Question 15: Check if Number is in Range
Write a Python program to check if a number is within a given range.

Answer and Explanation:
We can use comparison operators, range() function, or built-in methods to check ranges.
"""

# Solution 1: Using comparison operators
def in_range_comparison(num, start, end):
    return start <= num <= end

# Solution 2: Using range() function
def in_range_range(num, start, end):
    return num in range(start, end + 1)

# Solution 3: Using if-else statements
def in_range_if(num, start, end):
    if num >= start and num <= end:
        return True
    else:
        return False

# Solution 4: Using min/max to handle reverse ranges
def in_range_minmax(num, start, end):
    return min(start, end) <= num <= max(start, end)

# Solution 5: Using lambda function
in_range_lambda = lambda num, start, end: start <= num <= end

# Test all solutions
test_cases = [
    (5, 1, 10),    # Normal case
    (15, 1, 10),   # Outside range
    (1, 1, 10),    # Boundary case (start)
    (10, 1, 10),   # Boundary case (end)
    (5, 10, 1),    # Reverse range
    (-5, -10, 0),  # Negative numbers
    (0, 0, 0)      # Single value range
]

for num, start, end in test_cases:
    result1 = in_range_comparison(num, start, end)
    result2 = in_range_range(num, start, end)
    result3 = in_range_if(num, start, end)
    result4 = in_range_minmax(num, start, end)
    result5 = in_range_lambda(num, start, end)
    print(f"Number {num} in range [{start}, {end}]: {result1} (comp: {result1}, range: {result2}, if: {result3}, minmax: {result4}, lambda: {result5})")

"""
Explanation:
- Chained comparison (start <= num <= end) is Pythonic and readable
- range(start, end+1) creates a sequence, 'in' checks membership
- if-else provides explicit conditional logic
- min/max handles cases where start > end
- lambda creates anonymous functions for simple operations
- All methods handle boundary conditions and negative numbers
- Chained comparison is most efficient and readable
"""

