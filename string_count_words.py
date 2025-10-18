"""
Question 16: Count Words in String
Write a Python program to count the number of words in a string.

Answer and Explanation:
We can split the string and count the resulting list elements, or use other methods.
"""

# Solution 1: Using split() method
def count_words_split(text):
    if not text.strip():
        return 0
    return len(text.split())

# Solution 2: Using split() with custom separator
def count_words_split_custom(text, separator=" "):
    if not text.strip():
        return 0
    return len(text.split(separator))

# Solution 3: Using loop to count spaces
def count_words_loop(text):
    if not text.strip():
        return 0
    
    word_count = 1  # At least one word if text is not empty
    for char in text:
        if char == ' ':
            word_count += 1
    return word_count

# Solution 4: Using regular expressions
import re

def count_words_regex(text):
    if not text.strip():
        return 0
    # Find all sequences of non-whitespace characters
    words = re.findall(r'\S+', text)
    return len(words)

# Solution 5: Using collections.Counter
from collections import Counter

def count_words_counter(text):
    if not text.strip():
        return 0
    words = text.split()
    return len(words)

# Test all solutions
test_strings = [
    "Hello World",
    "Python is awesome",
    "   Multiple   spaces   between   words   ",
    "SingleWord",
    "",
    "   ",
    "One two three four five"
]

for text in test_strings:
    result1 = count_words_split(text)
    result2 = count_words_split_custom(text)
    result3 = count_words_loop(text)
    result4 = count_words_regex(text)
    result5 = count_words_counter(text)
    print(f"Text: '{text}'")
    print(f"Words: {result1} (split: {result1}, custom: {result2}, loop: {result3}, regex: {result4}, counter: {result5})")
    print()

"""
Explanation:
- split() without arguments splits on whitespace and removes empty strings
- strip() removes leading/trailing whitespace
- Loop method counts spaces to determine word count
- Regular expressions \S+ matches non-whitespace sequences
- All methods handle multiple spaces, empty strings, and edge cases
- split() is the most straightforward and reliable method
- Regular expressions are powerful for complex text processing
"""

