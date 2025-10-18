"""
Question 44: Merge Dictionaries
Write a Python program to merge two or more dictionaries.

Answer and Explanation:
Merging dictionaries combines key-value pairs from multiple dictionaries.
"""

# Solution 1: Using update() method
def merge_dicts_update(dict1, dict2):
    result = dict1.copy()  # Create a copy to avoid modifying original
    result.update(dict2)
    return result

# Solution 2: Using ** operator (Python 3.5+)
def merge_dicts_unpacking(dict1, dict2):
    return {**dict1, **dict2}

# Solution 3: Using | operator (Python 3.9+)
def merge_dicts_union(dict1, dict2):
    return dict1 | dict2

# Solution 4: Merge multiple dictionaries
def merge_multiple_dicts(*dicts):
    result = {}
    for d in dicts:
        result.update(d)
    return result

# Solution 5: Handle conflicts (dict2 overwrites dict1)
def merge_with_conflict_resolution(dict1, dict2):
    result = dict1.copy()
    for key, value in dict2.items():
        if key in result:
            print(f"Conflict: '{key}' exists in both dicts. Using value from dict2: {value}")
        result[key] = value
    return result

# Solution 6: Merge with custom conflict resolution
def merge_with_custom_resolution(dict1, dict2, conflict_resolver):
    result = dict1.copy()
    for key, value in dict2.items():
        if key in result:
            result[key] = conflict_resolver(result[key], value)
        else:
            result[key] = value
    return result

# Test the functions
dict1 = {"a": 1, "b": 2, "c": 3}
dict2 = {"b": 20, "d": 4, "e": 5}
dict3 = {"f": 6, "g": 7}

print("Dict1:", dict1)
print("Dict2:", dict2)
print("Dict3:", dict3)

# Test different merge methods
result1 = merge_dicts_update(dict1, dict2)
print("Merge with update():", result1)

result2 = merge_dicts_unpacking(dict1, dict2)
print("Merge with unpacking:", result2)

result3 = merge_dicts_union(dict1, dict2)
print("Merge with union operator:", result3)

result4 = merge_multiple_dicts(dict1, dict2, dict3)
print("Merge multiple dicts:", result4)

result5 = merge_with_conflict_resolution(dict1, dict2)
print("Merge with conflict resolution:", result5)

# Custom conflict resolver (add values)
def add_values(val1, val2):
    return val1 + val2

result6 = merge_with_custom_resolution(dict1, dict2, add_values)
print("Merge with custom resolver (add):", result6)

"""
Explanation:
- .update() modifies the original dict, so use .copy() first
- ** operator unpacks dictionaries into new dictionary
- | operator is the union operator for dictionaries (Python 3.9+)
- *dicts allows variable number of dictionary arguments
- Conflict resolution determines what happens when keys overlap
- Custom resolvers can implement any logic for handling conflicts
- All methods handle different scenarios for merging dictionaries
"""
