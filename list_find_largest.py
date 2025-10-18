"""
Question 13: Find Largest Number in List
Write a Python program to find the largest number in a list.

Answer and Explanation:
We can use loops, built-in functions, or sorting to find the maximum value.
"""

# Solution 1: Using built-in max() function
def find_max_builtin(numbers):
    if not numbers:
        return None
    return max(numbers)

# Solution 2: Using loop
def find_max_loop(numbers):
    if not numbers:
        return None
    
    max_num = numbers[0]
    for num in numbers[1:]:
        if num > max_num:
            max_num = num
    return max_num

# Solution 3: Using sorting
def find_max_sort(numbers):
    if not numbers:
        return None
    return sorted(numbers)[-1]

# Solution 4: Using reduce (functional approach)
from functools import reduce

def find_max_reduce(numbers):
    if not numbers:
        return None
    return reduce(lambda x, y: x if x > y else y, numbers)

# Solution 5: Using recursion
def find_max_recursive(numbers):
    if not numbers:
        return None
    if len(numbers) == 1:
        return numbers[0]
    
    max_rest = find_max_recursive(numbers[1:])
    return numbers[0] if numbers[0] > max_rest else max_rest

# Test all solutions
test_lists = [
    [1, 5, 3, 9, 2],
    [10, 20, 30, 40],
    [5],
    [-1, -5, -3, -9],
    []
]

for numbers in test_lists:
    result1 = find_max_builtin(numbers)
    result2 = find_max_loop(numbers)
    result3 = find_max_sort(numbers)
    result4 = find_max_reduce(numbers)
    result5 = find_max_recursive(numbers)
    print(f"List: {numbers}")
    print(f"Max: {result1} (builtin: {result1}, loop: {result2}, sort: {result3}, reduce: {result4}, recursive: {result5})")
    print()

"""
Explanation:
- max() is the most efficient built-in solution
- Loop method compares each element with current maximum
- sorted() returns a new sorted list, [-1] gets the last (largest) element
- reduce() applies a function cumulatively to items in a sequence
- Recursive method finds max of rest and compares with first element
- Handle empty lists by returning None
- All methods work with negative numbers and single-element lists
"""

