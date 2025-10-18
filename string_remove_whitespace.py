"""
Question 36: Remove Whitespace from String
Write a Python program to remove whitespace from a string.

Answer and Explanation:
We can use built-in string methods or custom approaches to remove different types of whitespace.
"""

# Solution 1: Remove all whitespace
def remove_all_whitespace(text):
    return text.replace(" ", "")

# Solution 2: Remove leading and trailing whitespace
def remove_leading_trailing_whitespace(text):
    return text.strip()

# Solution 3: Remove leading whitespace only
def remove_leading_whitespace(text):
    return text.lstrip()

# Solution 4: Remove trailing whitespace only
def remove_trailing_whitespace(text):
    return text.rstrip()

# Solution 5: Remove all types of whitespace (spaces, tabs, newlines)
import re

def remove_all_whitespace_regex(text):
    return re.sub(r'\s+', '', text)

# Solution 6: Replace multiple spaces with single space
def normalize_whitespace(text):
    return re.sub(r'\s+', ' ', text).strip()

# Solution 7: Remove specific whitespace characters
def remove_specific_whitespace(text, chars_to_remove=" \t\n\r"):
    for char in chars_to_remove:
        text = text.replace(char, "")
    return text

# Solution 8: Using join and split
def remove_whitespace_join_split(text):
    return ''.join(text.split())

# Solution 9: Remove whitespace from specific positions
def remove_whitespace_positions(text, remove_leading=True, remove_trailing=True, remove_middle=False):
    if remove_leading:
        text = text.lstrip()
    if remove_trailing:
        text = text.rstrip()
    if remove_middle:
        text = re.sub(r'\s+', '', text)
    return text

# Test all solutions
test_strings = [
    "  hello world  ",
    "hello   world",
    "\t\thello\t\t",
    "\n\nhello\n\n",
    "  hello   world  ",
    "hello\t\tworld",
    "hello\n\nworld",
    "  \t\n  hello  \t\n  world  \t\n  ",
    "",
    "   ",
    "hello world"
]

print("Original | strip() | lstrip() | rstrip() | replace() | regex | normalize | join_split")
print("-" * 95)

for text in test_strings:
    result1 = remove_leading_trailing_whitespace(text)
    result2 = remove_leading_whitespace(text)
    result3 = remove_trailing_whitespace(text)
    result4 = remove_all_whitespace(text)
    result5 = remove_all_whitespace_regex(text)
    result6 = normalize_whitespace(text)
    result7 = remove_whitespace_join_split(text)
    
    # Show results with quotes to see whitespace
    print(f"'{text:20s}' | '{result1:7s}' | '{result2:8s}' | '{result3:8s}' | '{result4:9s}' | '{result5:5s}' | '{result6:9s}' | '{result7:10s}'")

# Test specific whitespace removal
print("\n=== Remove Specific Whitespace Characters ===")
text = "hello\tworld\npython\rprogramming"
print(f"Original: '{text}'")
print(f"Remove spaces only: '{remove_specific_whitespace(text, ' ')}'")
print(f"Remove tabs only: '{remove_specific_whitespace(text, '\t')}'")
print(f"Remove newlines only: '{remove_specific_whitespace(text, '\n')}'")
print(f"Remove all whitespace: '{remove_specific_whitespace(text)}'")

# Test position-based removal
print("\n=== Position-Based Whitespace Removal ===")
text = "  hello   world  "
print(f"Original: '{text}'")
print(f"Leading only: '{remove_whitespace_positions(text, True, False, False)}'")
print(f"Trailing only: '{remove_whitespace_positions(text, False, True, False)}'")
print(f"Middle only: '{remove_whitespace_positions(text, False, False, True)}'")
print(f"All positions: '{remove_whitespace_positions(text, True, True, True)}'")

# Performance comparison
import time

large_text = "  hello world  " * 1000

print(f"\n=== Performance Test (text length: {len(large_text)}) ===")

start = time.time()
result1 = remove_all_whitespace(large_text)
time1 = time.time() - start

start = time.time()
result2 = remove_all_whitespace_regex(large_text)
time2 = time.time() - start

start = time.time()
result3 = remove_whitespace_join_split(large_text)
time3 = time.time() - start

print(f"replace() method: {time1:.6f} seconds")
print(f"regex method: {time2:.6f} seconds")
print(f"join/split method: {time3:.6f} seconds")

"""
Explanation:
- strip() removes leading and trailing whitespace
- lstrip() removes only leading whitespace
- rstrip() removes only trailing whitespace
- replace() removes specific characters (spaces only)
- Regular expressions handle all whitespace types (\s+)
- normalize_whitespace() replaces multiple spaces with single space
- join/split method removes all whitespace efficiently
- Different methods handle different types of whitespace
- Performance varies based on method and text size
"""

