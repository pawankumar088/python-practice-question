"""
Question 21: Check if List is Empty
Write a Python program to check if a list is empty.

Answer and Explanation:
We can use various methods to check if a list has no elements.
"""

# Solution 1: Using len() function
def is_empty_len(lst):
    return len(lst) == 0

# Solution 2: Using boolean conversion
def is_empty_bool(lst):
    return not lst

# Solution 3: Using direct comparison
def is_empty_compare(lst):
    return lst == []

# Solution 4: Using 'not' operator
def is_empty_not(lst):
    return not lst

# Solution 5: Using any() function
def is_empty_any(lst):
    return not any(lst)

# Solution 6: Using try-except with index
def is_empty_try(lst):
    try:
        lst[0]
        return False
    except IndexError:
        return True

# Test all solutions
test_lists = [
    [],                    # Empty list
    [1, 2, 3],            # Non-empty list
    [0],                  # List with zero
    [False],              # List with False
    [None],               # List with None
    [""],                 # List with empty string
    [1, 2, 3, 4, 5]      # Another non-empty list
]

for lst in test_lists:
    result1 = is_empty_len(lst)
    result2 = is_empty_bool(lst)
    result3 = is_empty_compare(lst)
    result4 = is_empty_not(lst)
    result5 = is_empty_any(lst)
    result6 = is_empty_try(lst)
    print(f"List: {lst}")
    print(f"Empty: {result1} (len: {result1}, bool: {result2}, compare: {result3}, not: {result4}, any: {result5}, try: {result6})")
    print()

"""
Explanation:
- len(lst) == 0 is explicit and clear
- not lst is the most Pythonic way (empty lists are falsy)
- lst == [] compares with empty list literal
- any(lst) returns False for empty lists
- try-except method attempts to access first element
- Empty lists evaluate to False in boolean context
- not lst is most efficient and readable
- All methods handle edge cases like [False] or [0]
"""

