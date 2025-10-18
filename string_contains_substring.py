"""
Question 18: Check if String Contains Substring
Write a Python program to check if a string contains a specific substring.

Answer and Explanation:
We can use the 'in' operator, find() method, or other string methods to check for substrings.
"""

# Solution 1: Using 'in' operator
def contains_substring_in(text, substring):
    return substring in text

# Solution 2: Using find() method
def contains_substring_find(text, substring):
    return text.find(substring) != -1

# Solution 3: Using index() method (with exception handling)
def contains_substring_index(text, substring):
    try:
        text.index(substring)
        return True
    except ValueError:
        return False

# Solution 4: Using count() method
def contains_substring_count(text, substring):
    return text.count(substring) > 0

# Solution 5: Using startswith() and endswith() for specific positions
def contains_substring_position(text, substring, start=0, end=None):
    if end is None:
        end = len(text)
    return text.find(substring, start, end) != -1

# Solution 6: Case-insensitive search
def contains_substring_case_insensitive(text, substring):
    return substring.lower() in text.lower()

# Test all solutions
test_cases = [
    ("Hello World", "World"),
    ("Python Programming", "Java"),
    ("Hello World", "hello"),
    ("", "test"),
    ("test", ""),
    ("Hello World", "o W"),
    ("Python", "Python")
]

for text, substring in test_cases:
    result1 = contains_substring_in(text, substring)
    result2 = contains_substring_find(text, substring)
    result3 = contains_substring_index(text, substring)
    result4 = contains_substring_count(text, substring)
    result5 = contains_substring_position(text, substring)
    result6 = contains_substring_case_insensitive(text, substring)
    print(f"Text: '{text}', Substring: '{substring}'")
    print(f"Contains: {result1} (in: {result1}, find: {result2}, index: {result3}, count: {result4}, position: {result5}, case_insensitive: {result6})")
    print()

"""
Explanation:
- 'in' operator is the most Pythonic and readable way
- find() returns index if found, -1 if not found
- index() raises ValueError if not found, so we use try-except
- count() returns number of occurrences (0 if not found)
- startswith() and endswith() check specific positions
- lower() converts to lowercase for case-insensitive comparison
- Empty string is always contained in any string
- 'in' operator is most efficient and readable
"""

