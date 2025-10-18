"""
Question 35: Find First Non-Repeating Character
Write a Python program to find the first non-repeating character in a string.

Answer and Explanation:
We need to find the first character that appears only once in the string.
"""

# Solution 1: Using two passes with count
def first_non_repeating_count(text):
    for char in text:
        if text.count(char) == 1:
            return char
    return None

# Solution 2: Using collections.Counter
from collections import Counter

def first_non_repeating_counter(text):
    char_count = Counter(text)
    for char in text:
        if char_count[char] == 1:
            return char
    return None

# Solution 3: Using dictionary to count
def first_non_repeating_dict(text):
    char_count = {}
    for char in text:
        char_count[char] = char_count.get(char, 0) + 1
    
    for char in text:
        if char_count[char] == 1:
            return char
    return None

# Solution 4: Using index and rindex
def first_non_repeating_index(text):
    for char in text:
        if text.index(char) == text.rindex(char):
            return char
    return None

# Solution 5: Using set to track seen characters
def first_non_repeating_set(text):
    seen = set()
    non_repeating = []
    
    for char in text:
        if char not in seen:
            seen.add(char)
            non_repeating.append(char)
        elif char in non_repeating:
            non_repeating.remove(char)
    
    return non_repeating[0] if non_repeating else None

# Solution 6: Case-insensitive version
def first_non_repeating_case_insensitive(text):
    text_lower = text.lower()
    char_count = Counter(text_lower)
    
    for char in text:
        if char_count[char.lower()] == 1:
            return char
    return None

# Solution 7: Return all non-repeating characters
def all_non_repeating_chars(text):
    char_count = Counter(text)
    return [char for char in text if char_count[char] == 1]

# Test all solutions
test_strings = [
    "hello",
    "python",
    "programming",
    "aabbcc",
    "abcdef",
    "aabbccddeeff",
    "Hello World",
    "",
    "a",
    "aa",
    "abccba"
]

print("String | count() | Counter | dict | index | set | case_insensitive")
print("-" * 75)

for text in test_strings:
    result1 = first_non_repeating_count(text)
    result2 = first_non_repeating_counter(text)
    result3 = first_non_repeating_dict(text)
    result4 = first_non_repeating_index(text)
    result5 = first_non_repeating_set(text)
    result6 = first_non_repeating_case_insensitive(text)
    
    print(f"'{text:11s}' | {str(result1):7s} | {str(result2):7s} | {str(result3):4s} | {str(result4):5s} | {str(result5):3s} | {str(result6):17s}")

# Test all non-repeating characters
print("\n=== All Non-Repeating Characters ===")
for text in ["hello", "python", "programming"]:
    all_non_repeating = all_non_repeating_chars(text)
    print(f"'{text}': {all_non_repeating}")

# Performance comparison
import time

large_text = "hello world" * 1000

print(f"\n=== Performance Test (text length: {len(large_text)}) ===")

start = time.time()
result1 = first_non_repeating_count(large_text)
time1 = time.time() - start

start = time.time()
result2 = first_non_repeating_counter(large_text)
time2 = time.time() - start

start = time.time()
result3 = first_non_repeating_dict(large_text)
time3 = time.time() - start

print(f"count() method: {time1:.6f} seconds, result: {result1}")
print(f"Counter method: {time2:.6f} seconds, result: {result2}")
print(f"dict method: {time3:.6f} seconds, result: {result3}")

# Find first non-repeating character with position
def first_non_repeating_with_position(text):
    char_count = Counter(text)
    for i, char in enumerate(text):
        if char_count[char] == 1:
            return char, i
    return None, -1

print("\n=== First Non-Repeating Character with Position ===")
for text in ["hello", "python", "programming"]:
    char, pos = first_non_repeating_with_position(text)
    print(f"'{text}': '{char}' at position {pos}")

"""
Explanation:
- count() method checks frequency of each character
- Counter provides efficient character counting
- Dictionary method manually tracks character frequencies
- index() and rindex() compare first and last occurrence positions
- Set method tracks seen characters and maintains non-repeating list
- Case-insensitive version converts to lowercase for comparison
- All methods handle edge cases like empty strings and single characters
- Counter method is most efficient for large strings
- Different methods have different time complexities
"""

