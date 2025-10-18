"""
Question 39: Find Longest Word in String
Write a Python program to find the longest word in a string.

Answer and Explanation:
We can split the string into words and find the word with maximum length.
"""

# Solution 1: Using max() with key parameter
def longest_word_max(text):
    if not text.strip():
        return None
    
    words = text.split()
    return max(words, key=len)

# Solution 2: Using loop
def longest_word_loop(text):
    if not text.strip():
        return None
    
    words = text.split()
    longest = words[0]
    for word in words[1:]:
        if len(word) > len(longest):
            longest = word
    return longest

# Solution 3: Using sorted()
def longest_word_sorted(text):
    if not text.strip():
        return None
    
    words = text.split()
    return sorted(words, key=len, reverse=True)[0]

# Solution 4: Find all longest words (if multiple have same length)
def all_longest_words(text):
    if not text.strip():
        return []
    
    words = text.split()
    if not words:
        return []
    
    max_length = max(len(word) for word in words)
    return [word for word in words if len(word) == max_length]

# Solution 5: Using reduce
from functools import reduce

def longest_word_reduce(text):
    if not text.strip():
        return None
    
    words = text.split()
    return reduce(lambda x, y: x if len(x) > len(y) else y, words)

# Solution 6: Handle punctuation
import re

def longest_word_no_punctuation(text):
    if not text.strip():
        return None
    
    # Remove punctuation and split
    clean_text = re.sub(r'[^\w\s]', '', text)
    words = clean_text.split()
    
    if not words:
        return None
    
    return max(words, key=len)

# Solution 7: Case-insensitive longest word
def longest_word_case_insensitive(text):
    if not text.strip():
        return None
    
    words = text.split()
    return max(words, key=lambda x: len(x.lower()))

# Solution 8: Find longest word with position
def longest_word_with_position(text):
    if not text.strip():
        return None, -1
    
    words = text.split()
    longest_word = max(words, key=len)
    position = words.index(longest_word)
    return longest_word, position

# Test all solutions
test_strings = [
    "Hello World Python Programming",
    "The quick brown fox jumps over the lazy dog",
    "Python is awesome",
    "a",
    "",
    "   ",
    "Hello, World! Python Programming.",
    "Multiple words with same length here",
    "Short words",
    "Very long word: supercalifragilisticexpialidocious"
]

print("Text | max() | loop | sorted | reduce | no_punctuation | case_insensitive")
print("-" * 85)

for text in test_strings:
    result1 = longest_word_max(text)
    result2 = longest_word_loop(text)
    result3 = longest_word_sorted(text)
    result4 = longest_word_reduce(text)
    result5 = longest_word_no_punctuation(text)
    result6 = longest_word_case_insensitive(text)
    
    print(f"'{text:30s}' | {str(result1):5s} | {str(result2):4s} | {str(result3):6s} | {str(result4):6s} | {str(result5):13s} | {str(result6):17s}")

# Test all longest words
print("\n=== All Longest Words ===")
for text in ["Hello World Python", "Multiple words with same length here", "a b c d"]:
    all_longest = all_longest_words(text)
    print(f"'{text}': {all_longest}")

# Test with position
print("\n=== Longest Word with Position ===")
for text in ["Hello World Python", "The quick brown fox", "a b c d"]:
    word, pos = longest_word_with_position(text)
    print(f"'{text}': '{word}' at position {pos}")

# Performance comparison
import time

large_text = "Hello World Python Programming " * 1000

print(f"\n=== Performance Test (text length: {len(large_text)}) ===")

start = time.time()
result1 = longest_word_max(large_text)
time1 = time.time() - start

start = time.time()
result2 = longest_word_loop(large_text)
time2 = time.time() - start

start = time.time()
result3 = longest_word_sorted(large_text)
time3 = time.time() - start

print(f"max() method: {time1:.6f} seconds, result: '{result1}'")
print(f"loop method: {time2:.6f} seconds, result: '{result2}'")
print(f"sorted() method: {time3:.6f} seconds, result: '{result3}'")

# Find longest word by character count
def longest_word_by_chars(text):
    if not text.strip():
        return None
    
    words = text.split()
    return max(words, key=len)

# Find longest word by word count (if words are sentences)
def longest_sentence(text):
    sentences = text.split('.')
    if not sentences:
        return None
    
    return max(sentences, key=lambda x: len(x.split()))

print("\n=== Longest Sentence ===")
text = "This is a short sentence. This is a much longer sentence with more words. Short."
longest_sent = longest_sentence(text)
print(f"Longest sentence: '{longest_sent.strip()}'")

"""
Explanation:
- max() with key=len is most Pythonic and efficient
- Loop method manually compares word lengths
- sorted() method sorts by length and takes first element
- reduce() applies comparison function cumulatively
- Regular expressions handle punctuation removal
- Case-insensitive version uses lower() for comparison
- All methods handle edge cases like empty strings
- max() method is fastest and most readable
"""

