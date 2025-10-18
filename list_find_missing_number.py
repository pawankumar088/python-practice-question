"""
Question 41: Count Words Starting with Vowel
Write a Python program to count words that start with a vowel.

Answer and Explanation:
We need to check the first character of each word to see if it's a vowel.
"""

# Solution 1: Using loop and startswith
def count_vowel_words_loop(text):
    vowels = "aeiouAEIOU"
    words = text.split()
    count = 0
    
    for word in words:
        if word and word[0] in vowels:
            count += 1
    return count

# Solution 2: Using list comprehension
def count_vowel_words_comprehension(text):
    vowels = "aeiouAEIOU"
    words = text.split()
    return len([word for word in words if word and word[0] in vowels])

# Solution 3: Using filter
def count_vowel_words_filter(text):
    vowels = "aeiouAEIOU"
    words = text.split()
    return len(list(filter(lambda word: word and word[0] in vowels, words)))

# Solution 4: Using sum and generator
def count_vowel_words_sum(text):
    vowels = "aeiouAEIOU"
    words = text.split()
    return sum(1 for word in words if word and word[0] in vowels)

# Solution 5: Case-insensitive version
def count_vowel_words_case_insensitive(text):
    vowels = "aeiou"
    words = text.split()
    return sum(1 for word in words if word and word[0].lower() in vowels)

# Solution 6: Using regular expressions
import re

def count_vowel_words_regex(text):
    # Find words that start with vowels (case insensitive)
    pattern = r'\b[aeiouAEIOU]\w*'
    matches = re.findall(pattern, text)
    return len(matches)

# Solution 7: Return list of vowel words
def get_vowel_words(text):
    vowels = "aeiouAEIOU"
    words = text.split()
    return [word for word in words if word and word[0] in vowels]

# Solution 8: Count by vowel type
def count_vowel_words_by_type(text):
    vowels = "aeiouAEIOU"
    words = text.split()
    vowel_counts = {'a': 0, 'e': 0, 'i': 0, 'o': 0, 'u': 0}
    
    for word in words:
        if word and word[0].lower() in vowels:
            vowel_counts[word[0].lower()] += 1
    
    return vowel_counts

# Test all solutions
test_strings = [
    "Apple is awesome",
    "Elephant eats eggs",
    "I love ice cream",
    "Orange is orange",
    "Umbrella under rain",
    "Hello world python",
    "AEIOU are vowels",
    "The quick brown fox",
    "Python programming language",
    "",
    "   ",
    "a e i o u",
    "An elephant in the room"
]

print("Text | loop | comprehension | filter | sum | case_insensitive | regex")
print("-" * 85)

for text in test_strings:
    result1 = count_vowel_words_loop(text)
    result2 = count_vowel_words_comprehension(text)
    result3 = count_vowel_words_filter(text)
    result4 = count_vowel_words_sum(text)
    result5 = count_vowel_words_case_insensitive(text)
    result6 = count_vowel_words_regex(text)
    
    print(f"'{text:25s}' | {result1:4d} | {result2:12d} | {result3:6d} | {result4:3d} | {result5:17d} | {result6:5d}")

# Test getting vowel words
print("\n=== Vowel Words ===")
for text in ["Apple is awesome", "Elephant eats eggs", "I love ice cream"]:
    vowel_words = get_vowel_words(text)
    print(f"'{text}': {vowel_words}")

# Test counting by vowel type
print("\n=== Count by Vowel Type ===")
for text in ["Apple is awesome", "Elephant eats eggs", "I love ice cream"]:
    vowel_counts = count_vowel_words_by_type(text)
    print(f"'{text}': {vowel_counts}")

# Performance comparison
import time

large_text = "Apple is awesome Elephant eats eggs I love ice cream Orange is orange Umbrella under rain " * 100

print(f"\n=== Performance Test (text length: {len(large_text)}) ===")

start = time.time()
result1 = count_vowel_words_loop(large_text)
time1 = time.time() - start

start = time.time()
result2 = count_vowel_words_comprehension(large_text)
time2 = time.time() - start

start = time.time()
result3 = count_vowel_words_sum(large_text)
time3 = time.time() - start

start = time.time()
result4 = count_vowel_words_regex(large_text)
time4 = time.time() - start

print(f"Loop method: {time1:.6f} seconds, result: {result1}")
print(f"Comprehension method: {time2:.6f} seconds, result: {result2}")
print(f"Sum method: {time3:.6f} seconds, result: {result3}")
print(f"Regex method: {time4:.6f} seconds, result: {result4}")

# Test with different vowel sets
print("\n=== Different Vowel Sets ===")
text = "Apple is awesome Elephant eats eggs"
vowel_sets = [
    ("aeiou", "lowercase"),
    ("AEIOU", "uppercase"),
    ("aeiouAEIOU", "both cases"),
    ("aeiouy", "including y")
]

for vowels, description in vowel_sets:
    count = sum(1 for word in text.split() if word and word[0] in vowels)
    print(f"{description}: {count}")

"""
Explanation:
- Loop method iterates through words and checks first character
- List comprehension creates list of vowel-starting words
- filter() creates iterator of matching words
- sum() with generator expression counts True values
- Case-insensitive version converts to lowercase
- Regular expressions use word boundaries (\b) for accurate matching
- All methods handle edge cases like empty strings and single characters
- sum() with generator is most memory efficient
"""

