"""
Question 45: Find Key by Value in Dictionary
Write a Python program to find a key by its value in a dictionary.

Answer and Explanation:
Finding keys by value requires searching through dictionary values.
"""

# Solution 1: Find first key with given value
def find_key_by_value(dictionary, target_value):
    for key, value in dictionary.items():
        if value == target_value:
            return key
    return None

# Solution 2: Find all keys with given value
def find_all_keys_by_value(dictionary, target_value):
    keys = []
    for key, value in dictionary.items():
        if value == target_value:
            keys.append(key)
    return keys

# Solution 3: Using list comprehension
def find_keys_comprehension(dictionary, target_value):
    return [key for key, value in dictionary.items() if value == target_value]

# Solution 4: Using filter() function
def find_keys_filter(dictionary, target_value):
    return list(filter(lambda item: item[1] == target_value, dictionary.items()))

# Solution 5: Create reverse dictionary
def create_reverse_dict(dictionary):
    reverse_dict = {}
    for key, value in dictionary.items():
        if value not in reverse_dict:
            reverse_dict[value] = []
        reverse_dict[value].append(key)
    return reverse_dict

# Solution 6: Find key with maximum/minimum value
def find_key_with_max_value(dictionary):
    if not dictionary:
        return None
    return max(dictionary, key=dictionary.get)

def find_key_with_min_value(dictionary):
    if not dictionary:
        return None
    return min(dictionary, key=dictionary.get)

# Test the functions
scores = {
    "Alice": 95,
    "Bob": 87,
    "Charlie": 95,
    "David": 78,
    "Eve": 95,
    "Frank": 82
}

print("Scores dictionary:", scores)

# Find first key with value 95
key1 = find_key_by_value(scores, 95)
print(f"First key with value 95: {key1}")

# Find all keys with value 95
keys1 = find_all_keys_by_value(scores, 95)
print(f"All keys with value 95: {keys1}")

# Using list comprehension
keys2 = find_keys_comprehension(scores, 95)
print(f"Keys with value 95 (comprehension): {keys2}")

# Using filter
keys3 = find_keys_filter(scores, 95)
print(f"Keys with value 95 (filter): {keys3}")

# Create reverse dictionary
reverse_scores = create_reverse_dict(scores)
print(f"Reverse dictionary: {reverse_scores}")

# Find key with maximum value
max_key = find_key_with_max_value(scores)
print(f"Key with maximum value: {max_key} (value: {scores[max_key]})")

# Find key with minimum value
min_key = find_key_with_min_value(scores)
print(f"Key with minimum value: {min_key} (value: {scores[min_key]})")

"""
Explanation:
- .items() returns key-value pairs as tuples
- List comprehension provides concise way to filter items
- filter() function applies a function to each item
- lambda functions are anonymous functions
- max() and min() can use key parameter for custom comparison
- .get() method safely accesses dictionary values
- Reverse dictionary groups multiple keys by same value
- All methods handle cases where value doesn't exist
"""
