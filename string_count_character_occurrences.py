"""
Question 32: Count Occurrences of Character
Write a Python program to count the occurrences of a specific character in a string.

Answer and Explanation:
We can use count() method, loops, or other approaches to count character occurrences.
"""

# Solution 1: Using count() method
def count_char_count(text, char):
    return text.count(char)

# Solution 2: Using loop
def count_char_loop(text, char):
    count = 0
    for c in text:
        if c == char:
            count += 1
    return count

# Solution 3: Using list comprehension
def count_char_comprehension(text, char):
    return len([c for c in text if c == char])

# Solution 4: Using filter
def count_char_filter(text, char):
    return len(list(filter(lambda c: c == char, text)))

# Solution 5: Using collections.Counter
from collections import Counter

def count_char_counter(text, char):
    counter = Counter(text)
    return counter[char]

# Solution 6: Case-insensitive count
def count_char_case_insensitive(text, char):
    return text.lower().count(char.lower())

# Solution 7: Count all characters
def count_all_chars(text):
    return dict(Counter(text))

# Solution 8: Count multiple characters
def count_multiple_chars(text, chars):
    result = {}
    for char in chars:
        result[char] = text.count(char)
    return result

# Test all solutions
test_cases = [
    ("Hello World", "l"),
    ("Python Programming", "m"),
    ("Mississippi", "s"),
    ("", "a"),
    ("aaaaa", "a"),
    ("Hello World", "x"),
    ("Case Sensitive", "s"),
    ("Case Sensitive", "S")
]

print("Text | Character | count() | loop | comprehension | filter | counter")
print("-" * 75)

for text, char in test_cases:
    result1 = count_char_count(text, char)
    result2 = count_char_loop(text, char)
    result3 = count_char_comprehension(text, char)
    result4 = count_char_filter(text, char)
    result5 = count_char_counter(text, char)
    
    print(f"'{text:15s}' | '{char}' | {result1:7d} | {result2:4d} | {result3:12d} | {result4:6d} | {result5:7d}")

# Test case-insensitive counting
print("\n=== Case-Insensitive Counting ===")
text = "Hello World"
char = "l"
result = count_char_case_insensitive(text, char)
print(f"'{text}' contains '{char}' (case-insensitive): {result} times")

# Test counting all characters
print("\n=== Count All Characters ===")
text = "Hello World"
all_counts = count_all_chars(text)
print(f"All character counts in '{text}':")
for char, count in sorted(all_counts.items()):
    print(f"  '{char}': {count}")

# Test counting multiple characters
print("\n=== Count Multiple Characters ===")
text = "Hello World"
chars_to_count = ['l', 'o', 'r', 'd']
multiple_counts = count_multiple_chars(text, chars_to_count)
print(f"Multiple character counts in '{text}':")
for char, count in multiple_counts.items():
    print(f"  '{char}': {count}")

# Performance comparison
import time

large_text = "Hello World" * 1000
char = "l"

print(f"\n=== Performance Test (text length: {len(large_text)}) ===")

start = time.time()
result1 = count_char_count(large_text, char)
time1 = time.time() - start

start = time.time()
result2 = count_char_loop(large_text, char)
time2 = time.time() - start

start = time.time()
result3 = count_char_comprehension(large_text, char)
time3 = time.time() - start

print(f"count() method: {time1:.6f} seconds, result: {result1}")
print(f"loop method: {time2:.6f} seconds, result: {result2}")
print(f"comprehension method: {time3:.6f} seconds, result: {result3}")

"""
Explanation:
- count() method is the most efficient and Pythonic way
- Loop method manually iterates and counts matches
- List comprehension creates list of matching characters then gets length
- filter() creates iterator of matching characters
- Counter from collections provides efficient counting
- Case-insensitive counting converts to lowercase first
- All methods handle empty strings and non-existent characters
- count() method is optimized at C level and fastest
"""

