"""
Question 17: Remove Duplicates from List
Write a Python program to remove duplicates from a list.

Answer and Explanation:
We can use sets, loops, or other methods to eliminate duplicate elements.
"""

# Solution 1: Using set (preserves order in Python 3.7+)
def remove_duplicates_set(lst):
    return list(dict.fromkeys(lst))  # Preserves order

# Solution 2: Using set (doesn't preserve order)
def remove_duplicates_set_simple(lst):
    return list(set(lst))

# Solution 3: Using loop
def remove_duplicates_loop(lst):
    unique_list = []
    for item in lst:
        if item not in unique_list:
            unique_list.append(item)
    return unique_list

# Solution 4: Using list comprehension
def remove_duplicates_comprehension(lst):
    unique_list = []
    [unique_list.append(item) for item in lst if item not in unique_list]
    return unique_list

# Solution 5: Using collections.OrderedDict
from collections import OrderedDict

def remove_duplicates_ordereddict(lst):
    return list(OrderedDict.fromkeys(lst))

# Test all solutions
test_lists = [
    [1, 2, 2, 3, 4, 4, 5],
    ['a', 'b', 'a', 'c', 'b'],
    [1, 1, 1, 1],
    [],
    [1, 2, 3, 4, 5],
    ['hello', 'world', 'hello', 'python']
]

for lst in test_lists:
    result1 = remove_duplicates_set(lst)
    result2 = remove_duplicates_set_simple(lst)
    result3 = remove_duplicates_loop(lst)
    result4 = remove_duplicates_comprehension(lst)
    result5 = remove_duplicates_ordereddict(lst)
    print(f"Original: {lst}")
    print(f"Unique: {result1} (dict: {result1}, set: {result2}, loop: {result3}, comp: {result4}, ordered: {result5})")
    print()

"""
Explanation:
- dict.fromkeys() creates a dictionary with unique keys, preserving order
- set() removes duplicates but doesn't preserve order
- Loop method checks if item already exists before adding
- List comprehension with side effects (not recommended but works)
- OrderedDict maintains insertion order for older Python versions
- 'not in' operator checks membership efficiently
- dict.fromkeys() is the most Pythonic way to preserve order
"""

