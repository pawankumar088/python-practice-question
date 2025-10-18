"""
Question 38: Convert List to String
Write a Python program to convert a list to a string.

Answer and Explanation:
We can use join() method, loops, or other approaches to convert list elements to a string.
"""

# Solution 1: Using join() method
def list_to_string_join(lst, separator=""):
    return separator.join(str(item) for item in lst)

# Solution 2: Using join() with map()
def list_to_string_map(lst, separator=""):
    return separator.join(map(str, lst))

# Solution 3: Using loop
def list_to_string_loop(lst, separator=""):
    if not lst:
        return ""
    
    result = str(lst[0])
    for item in lst[1:]:
        result += separator + str(item)
    return result

# Solution 4: Using reduce
from functools import reduce

def list_to_string_reduce(lst, separator=""):
    if not lst:
        return ""
    return reduce(lambda x, y: str(x) + separator + str(y), lst)

# Solution 5: Using list comprehension with join
def list_to_string_comprehension(lst, separator=""):
    return separator.join([str(item) for item in lst])

# Solution 6: Handle different data types
def list_to_string_mixed(lst, separator=", "):
    return separator.join(str(item) for item in lst)

# Solution 7: Custom formatting
def list_to_string_formatted(lst, separator=", ", prefix="[", suffix="]"):
    if not lst:
        return prefix + suffix
    return prefix + separator.join(str(item) for item in lst) + suffix

# Solution 8: Using f-strings
def list_to_string_fstring(lst, separator=", "):
    if not lst:
        return ""
    return separator.join(f"{item}" for item in lst)

# Test all solutions
test_lists = [
    ["hello", "world", "python"],
    [1, 2, 3, 4, 5],
    ["a", "b", "c"],
    [],
    [1, "hello", 3.14, True],
    ["single"],
    [1, 2, 3, 4, 5],
    ["apple", "banana", "cherry"]
]

separators = ["", " ", ", ", "-", " | "]

print("List | join() | map() | loop | reduce | comprehension | mixed | formatted")
print("-" * 85)

for lst in test_lists:
    result1 = list_to_string_join(lst)
    result2 = list_to_string_map(lst)
    result3 = list_to_string_loop(lst)
    result4 = list_to_string_reduce(lst)
    result5 = list_to_string_comprehension(lst)
    result6 = list_to_string_mixed(lst)
    result7 = list_to_string_formatted(lst)
    
    print(f"{str(lst):20s} | {result1:6s} | {result2:5s} | {result3:4s} | {result4:6s} | {result5:12s} | {result6:5s} | {result7:9s}")

# Test with different separators
print("\n=== Different Separators ===")
lst = ["apple", "banana", "cherry"]
for sep in separators:
    result = list_to_string_join(lst, sep)
    print(f"Separator '{sep}': '{result}'")

# Test with mixed data types
print("\n=== Mixed Data Types ===")
mixed_list = [1, "hello", 3.14, True, None]
result = list_to_string_mixed(mixed_list, ", ")
print(f"Mixed list: {result}")

# Test custom formatting
print("\n=== Custom Formatting ===")
lst = ["a", "b", "c"]
formats = [
    ("", "", ""),           # No formatting
    ("[", "]", ""),         # List-like
    ("(", ")", ", "),       # Tuple-like
    ("{", "}", " | "),      # Set-like
    ("", "", " -> "),       # Arrow separator
]

for prefix, suffix, sep in formats:
    result = list_to_string_formatted(lst, sep, prefix, suffix)
    print(f"Format '{prefix}...{suffix}' with '{sep}': '{result}'")

# Performance comparison
import time

large_list = list(range(1000))

print(f"\n=== Performance Test (list size: {len(large_list)}) ===")

start = time.time()
result1 = list_to_string_join(large_list, ", ")
time1 = time.time() - start

start = time.time()
result2 = list_to_string_map(large_list, ", ")
time2 = time.time() - start

start = time.time()
result3 = list_to_string_loop(large_list, ", ")
time3 = time.time() - start

print(f"join() method: {time1:.6f} seconds")
print(f"map() method: {time2:.6f} seconds")
print(f"loop method: {time3:.6f} seconds")

# Convert list of lists to string
print("\n=== List of Lists ===")
nested_list = [["a", "b"], ["c", "d"], ["e", "f"]]
result = list_to_string_join(nested_list, " | ")
print(f"Nested list: {result}")

# Convert with custom item formatting
def list_to_string_custom_format(lst, item_format="'{}'", separator=", "):
    return separator.join(item_format.format(item) for item in lst)

print("\n=== Custom Item Formatting ===")
lst = ["apple", "banana", "cherry"]
result = list_to_string_custom_format(lst, "'{}'", " | ")
print(f"Custom format: {result}")

"""
Explanation:
- join() method is most efficient and Pythonic
- map(str, lst) converts all items to strings before joining
- Loop method manually concatenates with separator
- reduce() applies function cumulatively to list items
- List comprehension provides readable syntax
- All methods handle empty lists and mixed data types
- Custom formatting allows flexible output styles
- join() method is fastest for large lists
"""

