"""
Question 11: Count Vowels in String
Write a Python program to count the number of vowels in a string.

Answer and Explanation:
We'll iterate through the string and count occurrences of vowels (a, e, i, o, u).
"""

# Solution 1: Using loop and if statements
def count_vowels_loop(text):
    vowels = "aeiouAEIOU"
    count = 0
    for char in text:
        if char in vowels:
            count += 1
    return count

# Solution 2: Using list comprehension
def count_vowels_comprehension(text):
    vowels = "aeiouAEIOU"
    return len([char for char in text if char in vowels])

# Solution 3: Using filter and lambda
def count_vowels_filter(text):
    vowels = "aeiouAEIOU"
    return len(list(filter(lambda char: char in vowels, text)))

# Solution 4: Using sum and generator expression
def count_vowels_sum(text):
    vowels = "aeiouAEIOU"
    return sum(1 for char in text if char in vowels)

# Solution 5: Using collections.Counter
from collections import Counter

def count_vowels_counter(text):
    vowels = "aeiouAEIOU"
    char_count = Counter(text.lower())
    return sum(char_count[vowel] for vowel in vowels)

# Test all solutions
test_strings = ["Hello World", "Python Programming", "AEIOU", "xyz", "The quick brown fox"]
for text in test_strings:
    result1 = count_vowels_loop(text)
    result2 = count_vowels_comprehension(text)
    result3 = count_vowels_filter(text)
    result4 = count_vowels_sum(text)
    result5 = count_vowels_counter(text)
    print(f"'{text}': {result1} vowels (loop: {result1}, comp: {result2}, filter: {result3}, sum: {result4}, counter: {result5})")

"""
Explanation:
- in operator checks if a character is in the vowels string
- List comprehension [char for char in text if condition] filters elements
- filter(function, iterable) returns elements where function is True
- lambda creates anonymous functions
- sum() with generator expression counts True values (1 for each vowel)
- Counter from collections module counts character frequencies
- All methods handle both uppercase and lowercase vowels
- Generator expressions are memory efficient for large strings
"""

