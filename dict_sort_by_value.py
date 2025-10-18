"""
Question 46: Sort Dictionary by Value
Write a Python program to sort a dictionary by its values.

Answer and Explanation:
Sorting dictionaries by values requires converting to list of tuples and sorting.
"""

# Solution 1: Sort by value (ascending)
def sort_dict_by_value_asc(dictionary):
    return dict(sorted(dictionary.items(), key=lambda item: item[1]))

# Solution 2: Sort by value (descending)
def sort_dict_by_value_desc(dictionary):
    return dict(sorted(dictionary.items(), key=lambda item: item[1], reverse=True))

# Solution 3: Using operator.itemgetter
import operator

def sort_dict_by_value_itemgetter(dictionary, reverse=False):
    return dict(sorted(dictionary.items(), key=operator.itemgetter(1), reverse=reverse))

# Solution 4: Sort by absolute value
def sort_dict_by_abs_value(dictionary):
    return dict(sorted(dictionary.items(), key=lambda item: abs(item[1])))

# Solution 5: Sort by value length (for string values)
def sort_dict_by_value_length(dictionary):
    return dict(sorted(dictionary.items(), key=lambda item: len(str(item[1]))))

# Solution 6: Sort by multiple criteria (value, then key)
def sort_dict_by_value_then_key(dictionary):
    return dict(sorted(dictionary.items(), key=lambda item: (item[1], item[0])))

# Solution 7: Get top N items by value
def get_top_n_by_value(dictionary, n):
    sorted_items = sorted(dictionary.items(), key=lambda item: item[1], reverse=True)
    return dict(sorted_items[:n])

# Test the functions
scores = {
    "Alice": 95,
    "Bob": 87,
    "Charlie": 92,
    "David": 78,
    "Eve": 88,
    "Frank": 82
}

print("Original scores:", scores)

# Sort ascending
sorted_asc = sort_dict_by_value_asc(scores)
print("Sorted by value (ascending):", sorted_asc)

# Sort descending
sorted_desc = sort_dict_by_value_desc(scores)
print("Sorted by value (descending):", sorted_desc)

# Using itemgetter
sorted_itemgetter = sort_dict_by_value_itemgetter(scores, reverse=True)
print("Sorted using itemgetter:", sorted_itemgetter)

# Test with mixed values
mixed_values = {"a": -5, "b": 10, "c": -2, "d": 8, "e": -1}
print("\nMixed values:", mixed_values)

# Sort by absolute value
sorted_abs = sort_dict_by_abs_value(mixed_values)
print("Sorted by absolute value:", sorted_abs)

# Test with string values
names_length = {"Alice": "Alice Johnson", "Bob": "Bob", "Charlie": "Charlie Brown"}
print("\nNames with lengths:", names_length)

# Sort by value length
sorted_length = sort_dict_by_value_length(names_length)
print("Sorted by value length:", sorted_length)

# Get top 3 scores
top_3 = get_top_n_by_value(scores, 3)
print("Top 3 scores:", top_3)

"""
Explanation:
- sorted() function sorts iterable and returns new list
- key parameter specifies function to extract comparison key
- lambda item: item[1] extracts value from (key, value) tuple
- reverse=True sorts in descending order
- operator.itemgetter(1) is more efficient than lambda for simple cases
- abs() function returns absolute value
- len() function returns length of string
- Multiple criteria sorting uses tuple (value, key)
- Slicing [:n] gets first n items from sorted list
- All methods preserve original dictionary and return new sorted dictionary
"""
