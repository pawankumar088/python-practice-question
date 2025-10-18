"""
Question 34: Check if Two Strings are Anagrams
Write a Python program to check if two strings are anagrams.

Answer and Explanation:
Anagrams are words formed by rearranging letters of another word. We can sort characters or count them.
"""

# Solution 1: Using sorted characters
def are_anagrams_sorted(str1, str2):
    # Remove spaces and convert to lowercase
    str1 = str1.replace(" ", "").lower()
    str2 = str2.replace(" ", "").lower()
    return sorted(str1) == sorted(str2)

# Solution 2: Using character count
def are_anagrams_count(str1, str2):
    str1 = str1.replace(" ", "").lower()
    str2 = str2.replace(" ", "").lower()
    
    if len(str1) != len(str2):
        return False
    
    # Count characters in first string
    char_count = {}
    for char in str1:
        char_count[char] = char_count.get(char, 0) + 1
    
    # Subtract characters from second string
    for char in str2:
        if char not in char_count:
            return False
        char_count[char] -= 1
        if char_count[char] == 0:
            del char_count[char]
    
    return len(char_count) == 0

# Solution 3: Using collections.Counter
from collections import Counter

def are_anagrams_counter(str1, str2):
    str1 = str1.replace(" ", "").lower()
    str2 = str2.replace(" ", "").lower()
    return Counter(str1) == Counter(str2)

# Solution 4: Using set and count
def are_anagrams_set_count(str1, str2):
    str1 = str1.replace(" ", "").lower()
    str2 = str2.replace(" ", "").lower()
    
    if len(str1) != len(str2):
        return False
    
    # Get unique characters
    unique_chars = set(str1)
    
    # Check if all characters have same count
    for char in unique_chars:
        if str1.count(char) != str2.count(char):
            return False
    
    return True

# Solution 5: Using ASCII values
def are_anagrams_ascii(str1, str2):
    str1 = str1.replace(" ", "").lower()
    str2 = str2.replace(" ", "").lower()
    
    if len(str1) != len(str2):
        return False
    
    # Sum ASCII values
    sum1 = sum(ord(char) for char in str1)
    sum2 = sum(ord(char) for char in str2)
    
    return sum1 == sum2

# Solution 6: Comprehensive anagram check
def are_anagrams_comprehensive(str1, str2):
    # Remove spaces, punctuation, and convert to lowercase
    import re
    str1 = re.sub(r'[^a-zA-Z]', '', str1).lower()
    str2 = re.sub(r'[^a-zA-Z]', '', str2).lower()
    
    return sorted(str1) == sorted(str2)

# Test all solutions
test_cases = [
    ("listen", "silent"),
    ("evil", "vile"),
    ("a gentleman", "elegant man"),
    ("debit card", "bad credit"),
    ("hello", "world"),
    ("", ""),
    ("a", "a"),
    ("ab", "ba"),
    ("abc", "bca"),
    ("listen", "silent"),
    ("The eyes", "They see"),
    ("Astronomer", "Moon starer")
]

print("String1 | String2 | Sorted | Count | Counter | Set+Count | ASCII | Comprehensive")
print("-" * 95)

for str1, str2 in test_cases:
    result1 = are_anagrams_sorted(str1, str2)
    result2 = are_anagrams_count(str1, str2)
    result3 = are_anagrams_counter(str1, str2)
    result4 = are_anagrams_set_count(str1, str2)
    result5 = are_anagrams_ascii(str1, str2)
    result6 = are_anagrams_comprehensive(str1, str2)
    
    print(f"'{str1:8s}' | '{str2:8s}' | {str(result1):6s} | {str(result2):5s} | {str(result3):7s} | {str(result4):9s} | {str(result5):5s} | {str(result6):12s}")

# Performance comparison
import time

str1 = "listen" * 100
str2 = "silent" * 100

print(f"\n=== Performance Test (strings of length {len(str1)}) ===")

start = time.time()
result1 = are_anagrams_sorted(str1, str2)
time1 = time.time() - start

start = time.time()
result2 = are_anagrams_count(str1, str2)
time2 = time.time() - start

start = time.time()
result3 = are_anagrams_counter(str1, str2)
time3 = time.time() - start

print(f"Sorted method: {time1:.6f} seconds, result: {result1}")
print(f"Count method: {time2:.6f} seconds, result: {result2}")
print(f"Counter method: {time3:.6f} seconds, result: {result3}")

# Find anagrams in a list
print("\n=== Find Anagrams in List ===")
word_list = ["listen", "silent", "evil", "vile", "hello", "world", "abc", "bca", "cab"]
anagram_groups = {}

for word in word_list:
    # Use sorted characters as key
    key = ''.join(sorted(word.lower()))
    if key not in anagram_groups:
        anagram_groups[key] = []
    anagram_groups[key].append(word)

print("Anagram groups:")
for key, group in anagram_groups.items():
    if len(group) > 1:
        print(f"  {group}")

"""
Explanation:
- Sorted method compares character-sorted versions of strings
- Count method manually counts character frequencies
- Counter provides efficient character counting
- Set+count method checks each unique character's frequency
- ASCII method sums character values (less reliable for anagrams)
- Comprehensive method handles punctuation and spaces
- All methods handle case-insensitive comparison
- Sorted method is most readable and reliable
- Counter method is most efficient for large strings
"""

