"""
Question 14: Calculate Sum of List Elements
Write a Python program to calculate the sum of all elements in a list.

Answer and Explanation:
We can use built-in sum() function, loops, or functional programming approaches.
"""

# Solution 1: Using built-in sum() function
def sum_list_builtin(numbers):
    return sum(numbers)

# Solution 2: Using loop
def sum_list_loop(numbers):
    total = 0
    for num in numbers:
        total += num
    return total

# Solution 3: Using reduce
from functools import reduce

def sum_list_reduce(numbers):
    if not numbers:
        return 0
    return reduce(lambda x, y: x + y, numbers)

# Solution 4: Using recursion
def sum_list_recursive(numbers):
    if not numbers:
        return 0
    if len(numbers) == 1:
        return numbers[0]
    return numbers[0] + sum_list_recursive(numbers[1:])

# Solution 5: Using while loop
def sum_list_while(numbers):
    total = 0
    index = 0
    while index < len(numbers):
        total += numbers[index]
        index += 1
    return total

# Test all solutions
test_lists = [
    [1, 2, 3, 4, 5],
    [10, 20, 30],
    [5],
    [-1, -2, -3],
    [],
    [1.5, 2.5, 3.5]
]

for numbers in test_lists:
    result1 = sum_list_builtin(numbers)
    result2 = sum_list_loop(numbers)
    result3 = sum_list_reduce(numbers)
    result4 = sum_list_recursive(numbers)
    result5 = sum_list_while(numbers)
    print(f"List: {numbers}")
    print(f"Sum: {result1} (builtin: {result1}, loop: {result2}, reduce: {result3}, recursive: {result4}, while: {result5})")
    print()

"""
Explanation:
- sum() is the most efficient and Pythonic solution
- Loop method accumulates total by adding each element
- reduce() applies addition function cumulatively
- Recursive method adds first element to sum of rest
- while loop uses index to iterate through list
- += operator is shorthand for total = total + num
- All methods handle empty lists, negative numbers, and floats
- Built-in sum() is optimized and handles edge cases automatically
"""

