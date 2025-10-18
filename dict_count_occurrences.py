"""
Question 47: Count Character Occurrences in Dictionary
Write a Python program to count occurrences of characters and store in dictionary.

Answer and Explanation:
Counting occurrences is a common task that can be efficiently done with dictionaries.
"""

# Solution 1: Count characters in string
def count_characters(text):
    char_count = {}
    for char in text:
        char_count[char] = char_count.get(char, 0) + 1
    return char_count

# Solution 2: Using collections.Counter
from collections import Counter

def count_characters_counter(text):
    return dict(Counter(text))

# Solution 3: Count words in text
def count_words(text):
    words = text.split()
    word_count = {}
    for word in words:
        # Remove punctuation and convert to lowercase
        clean_word = word.strip(".,!?;:").lower()
        if clean_word:
            word_count[clean_word] = word_count.get(clean_word, 0) + 1
    return word_count

# Solution 4: Count elements in list
def count_list_elements(lst):
    element_count = {}
    for element in lst:
        element_count[element] = element_count.get(element, 0) + 1
    return element_count

# Solution 5: Count with case sensitivity option
def count_characters_case_sensitive(text, case_sensitive=True):
    if not case_sensitive:
        text = text.lower()
    
    char_count = {}
    for char in text:
        char_count[char] = char_count.get(char, 0) + 1
    return char_count

# Solution 6: Count only alphanumeric characters
def count_alphanumeric(text):
    char_count = {}
    for char in text:
        if char.isalnum():
            char_count[char] = char_count.get(char, 0) + 1
    return char_count

# Solution 7: Get most common elements
def get_most_common(dictionary, n=3):
    sorted_items = sorted(dictionary.items(), key=lambda item: item[1], reverse=True)
    return dict(sorted_items[:n])

# Test the functions
sample_text = "Hello, World! This is a test. Hello again!"
print("Sample text:", sample_text)

# Count characters
char_count = count_characters(sample_text)
print("Character count:", char_count)

# Using Counter
char_count_counter = count_characters_counter(sample_text)
print("Character count (Counter):", char_count_counter)

# Count words
word_count = count_words(sample_text)
print("Word count:", word_count)

# Count list elements
sample_list = [1, 2, 3, 1, 2, 1, 4, 5, 3, 1]
print(f"\nSample list: {sample_list}")
list_count = count_list_elements(sample_list)
print("List element count:", list_count)

# Case sensitive vs insensitive
print("\nCase sensitive count:")
case_sensitive_count = count_characters_case_sensitive(sample_text, True)
print(case_sensitive_count)

print("Case insensitive count:")
case_insensitive_count = count_characters_case_sensitive(sample_text, False)
print(case_insensitive_count)

# Count only alphanumeric
alnum_count = count_alphanumeric(sample_text)
print("Alphanumeric count:", alnum_count)

# Most common characters
most_common = get_most_common(char_count, 3)
print("Most common characters:", most_common)

"""
Explanation:
- .get(key, default) returns value for key or default if key doesn't exist
- collections.Counter is specialized for counting hashable objects
- .split() splits string into list of words
- .strip() removes specified characters from ends
- .isalnum() checks if character is alphanumeric
- .lower() converts string to lowercase
- sorted() with key parameter sorts by count (value)
- Counter provides most_common() method for top elements
- All methods handle empty strings and edge cases
"""
