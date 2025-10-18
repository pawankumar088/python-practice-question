"""
Question 20: Calculate Average of List
Write a Python program to calculate the average of numbers in a list.

Answer and Explanation:
We can use built-in functions, loops, or statistical functions to calculate the mean.
"""

# Solution 1: Using sum() and len()
def average_basic(numbers):
    if not numbers:
        return 0
    return sum(numbers) / len(numbers)

# Solution 2: Using statistics.mean()
import statistics

def average_statistics(numbers):
    if not numbers:
        return 0
    return statistics.mean(numbers)

# Solution 3: Using loop
def average_loop(numbers):
    if not numbers:
        return 0
    
    total = 0
    count = 0
    for num in numbers:
        total += num
        count += 1
    return total / count

# Solution 4: Using reduce
from functools import reduce

def average_reduce(numbers):
    if not numbers:
        return 0
    total = reduce(lambda x, y: x + y, numbers)
    return total / len(numbers)

# Solution 5: Using numpy (if available)
try:
    import numpy as np
    def average_numpy(numbers):
        if not numbers:
            return 0
        return np.mean(numbers)
except ImportError:
    def average_numpy(numbers):
        return "NumPy not available"

# Solution 6: With error handling
def average_safe(numbers):
    try:
        if not numbers:
            return 0
        return sum(numbers) / len(numbers)
    except (TypeError, ZeroDivisionError):
        return "Invalid input"

# Test all solutions
test_lists = [
    [1, 2, 3, 4, 5],
    [10, 20, 30, 40, 50],
    [5],
    [1.5, 2.5, 3.5, 4.5],
    [],
    [-1, -2, -3, -4, -5],
    [0, 0, 0, 0]
]

for numbers in test_lists:
    result1 = average_basic(numbers)
    result2 = average_statistics(numbers)
    result3 = average_loop(numbers)
    result4 = average_reduce(numbers)
    result5 = average_numpy(numbers)
    result6 = average_safe(numbers)
    print(f"Numbers: {numbers}")
    print(f"Average: {result1:.2f} (basic: {result1:.2f}, stats: {result2:.2f}, loop: {result3:.2f}, reduce: {result4:.2f}, numpy: {result5}, safe: {result6})")
    print()

"""
Explanation:
- sum() adds all numbers, len() counts elements
- statistics.mean() is the standard library function for mean
- Loop method manually accumulates sum and count
- reduce() applies addition cumulatively
- NumPy provides optimized numerical operations
- Error handling prevents division by zero and type errors
- All methods handle empty lists and different data types
- Basic method (sum/len) is most efficient and readable
"""

