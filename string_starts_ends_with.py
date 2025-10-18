"""
Question 23: Check if String Starts/Ends with Substring
Write a Python program to check if a string starts or ends with a specific substring.

Answer and Explanation:
We can use built-in string methods to check prefixes and suffixes.
"""

# Solution 1: Using startswith() and endswith()
def check_prefix_suffix(text, prefix, suffix):
    return {
        'starts_with': text.startswith(prefix),
        'ends_with': text.endswith(suffix)
    }

# Solution 2: Using slicing
def check_prefix_suffix_slice(text, prefix, suffix):
    starts_with = text[:len(prefix)] == prefix if len(prefix) <= len(text) else False
    ends_with = text[-len(suffix):] == suffix if len(suffix) <= len(text) else False
    return {
        'starts_with': starts_with,
        'ends_with': ends_with
    }

# Solution 3: Using find() method
def check_prefix_suffix_find(text, prefix, suffix):
    starts_with = text.find(prefix) == 0
    ends_with = text.rfind(suffix) == len(text) - len(suffix) if len(suffix) <= len(text) else False
    return {
        'starts_with': starts_with,
        'ends_with': ends_with
    }

# Solution 4: Case-insensitive check
def check_prefix_suffix_case_insensitive(text, prefix, suffix):
    return {
        'starts_with': text.lower().startswith(prefix.lower()),
        'ends_with': text.lower().endswith(suffix.lower())
    }

# Solution 5: Check multiple prefixes/suffixes
def check_multiple_prefix_suffix(text, prefixes, suffixes):
    return {
        'starts_with_any': text.startswith(tuple(prefixes)),
        'ends_with_any': text.endswith(tuple(suffixes))
    }

# Test all solutions
test_cases = [
    ("Hello World", "Hello", "World"),
    ("Python Programming", "Python", "ing"),
    ("test.txt", "test", ".txt"),
    ("Hello World", "hello", "world"),  # Case sensitive
    ("", "prefix", "suffix"),
    ("a", "a", "a"),
    ("Hello World", "He", "ld")
]

for text, prefix, suffix in test_cases:
    result1 = check_prefix_suffix(text, prefix, suffix)
    result2 = check_prefix_suffix_slice(text, prefix, suffix)
    result3 = check_prefix_suffix_find(text, prefix, suffix)
    result4 = check_prefix_suffix_case_insensitive(text, prefix, suffix)
    
    print(f"Text: '{text}', Prefix: '{prefix}', Suffix: '{suffix}'")
    print(f"Starts with: {result1['starts_with']} (builtin: {result1['starts_with']}, slice: {result2['starts_with']}, find: {result3['starts_with']}, case_insensitive: {result4['starts_with']})")
    print(f"Ends with: {result1['ends_with']} (builtin: {result1['ends_with']}, slice: {result2['ends_with']}, find: {result3['ends_with']}, case_insensitive: {result4['ends_with']})")
    print()

# Test multiple prefixes/suffixes
text = "Hello World"
prefixes = ["Hello", "Hi", "Hey"]
suffixes = ["World", "Earth", "Planet"]
result5 = check_multiple_prefix_suffix(text, prefixes, suffixes)
print(f"Text: '{text}'")
print(f"Starts with any of {prefixes}: {result5['starts_with_any']}")
print(f"Ends with any of {suffixes}: {result5['ends_with_any']}")

"""
Explanation:
- startswith() and endswith() are the most efficient built-in methods
- Slicing [:] extracts substrings for comparison
- find() returns index, 0 means starts with
- rfind() searches from right, returns last occurrence index
- lower() enables case-insensitive comparison
- startswith() and endswith() accept tuples for multiple options
- All methods handle edge cases like empty strings
- Built-in methods are optimized and most readable
"""

