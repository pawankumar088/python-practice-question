"""
Question 40: Check if String is Palindrome (Case Insensitive)
Write a Python program to check if a string is a palindrome, ignoring case.

Answer and Explanation:
A palindrome reads the same forwards and backwards. We need to handle case insensitivity.
"""

# Solution 1: Simple case-insensitive palindrome check
def is_palindrome_case_insensitive(text):
    # Remove spaces and convert to lowercase
    cleaned = text.replace(" ", "").lower()
    return cleaned == cleaned[::-1]

# Solution 2: Using two pointers
def is_palindrome_pointers(text):
    cleaned = text.replace(" ", "").lower()
    left, right = 0, len(cleaned) - 1
    
    while left < right:
        if cleaned[left] != cleaned[right]:
            return False
        left += 1
        right -= 1
    return True

# Solution 3: Using regular expressions to remove non-alphabetic characters
import re

def is_palindrome_regex(text):
    # Remove all non-alphabetic characters and convert to lowercase
    cleaned = re.sub(r'[^a-zA-Z]', '', text).lower()
    return cleaned == cleaned[::-1]

# Solution 4: Using stack approach
def is_palindrome_stack(text):
    cleaned = text.replace(" ", "").lower()
    stack = []
    
    # Push first half
    for i in range(len(cleaned) // 2):
        stack.append(cleaned[i])
    
    # Compare with second half
    start = len(cleaned) // 2 + (1 if len(cleaned) % 2 == 1 else 0)
    for i in range(start, len(cleaned)):
        if stack.pop() != cleaned[i]:
            return False
    return True

# Solution 5: Recursive approach
def is_palindrome_recursive(text):
    cleaned = text.replace(" ", "").lower()
    
    def helper(s, left, right):
        if left >= right:
            return True
        if s[left] != s[right]:
            return False
        return helper(s, left + 1, right - 1)
    
    return helper(cleaned, 0, len(cleaned) - 1)

# Solution 6: Handle punctuation and special characters
def is_palindrome_comprehensive(text):
    # Remove all non-alphabetic characters
    cleaned = re.sub(r'[^a-zA-Z]', '', text).lower()
    return cleaned == cleaned[::-1]

# Solution 7: Check multiple palindromes
def check_multiple_palindromes(texts):
    results = {}
    for text in texts:
        results[text] = is_palindrome_case_insensitive(text)
    return results

# Solution 8: Find longest palindrome substring
def longest_palindrome_substring(text):
    cleaned = text.replace(" ", "").lower()
    max_length = 0
    longest_palindrome = ""
    
    for i in range(len(cleaned)):
        for j in range(i, len(cleaned)):
            substring = cleaned[i:j+1]
            if substring == substring[::-1] and len(substring) > max_length:
                max_length = len(substring)
                longest_palindrome = substring
    
    return longest_palindrome

# Test all solutions
test_strings = [
    "racecar",
    "A man a plan a canal Panama",
    "Hello World",
    "Madam",
    "12321",
    "race a car",
    "Was it a car or a cat I saw?",
    "No lemon, no melon",
    "A Santa at NASA",
    "Mr. Owl ate my metal worm",
    "Step on no pets",
    "Never odd or even",
    "Red rum, sir, is murder",
    "Eva, can I see bees in a cave?",
    "A Toyota's a Toyota",
    "a",
    "",
    "   ",
    "ab",
    "abc"
]

print("String | case_insensitive | pointers | regex | stack | recursive | comprehensive")
print("-" * 85)

for text in test_strings:
    result1 = is_palindrome_case_insensitive(text)
    result2 = is_palindrome_pointers(text)
    result3 = is_palindrome_regex(text)
    result4 = is_palindrome_stack(text)
    result5 = is_palindrome_recursive(text)
    result6 = is_palindrome_comprehensive(text)
    
    print(f"'{text:25s}' | {str(result1):15s} | {str(result2):8s} | {str(result3):5s} | {str(result4):5s} | {str(result5):9s} | {str(result6):12s}")

# Test multiple palindromes
print("\n=== Multiple Palindrome Check ===")
test_list = ["racecar", "hello", "Madam", "python"]
results = check_multiple_palindromes(test_list)
for text, is_palindrome in results.items():
    print(f"'{text}': {is_palindrome}")

# Test longest palindrome substring
print("\n=== Longest Palindrome Substring ===")
test_texts = ["racecar", "hello", "abacabad", "forgeeksskeegfor"]
for text in test_texts:
    longest = longest_palindrome_substring(text)
    print(f"'{text}': '{longest}'")

# Performance comparison
import time

large_text = "A man a plan a canal Panama" * 100

print(f"\n=== Performance Test (text length: {len(large_text)}) ===")

start = time.time()
result1 = is_palindrome_case_insensitive(large_text)
time1 = time.time() - start

start = time.time()
result2 = is_palindrome_pointers(large_text)
time2 = time.time() - start

start = time.time()
result3 = is_palindrome_regex(large_text)
time3 = time.time() - start

print(f"Case insensitive: {time1:.6f} seconds, result: {result1}")
print(f"Pointers method: {time2:.6f} seconds, result: {result2}")
print(f"Regex method: {time3:.6f} seconds, result: {result3}")

# Check palindromes with different character sets
print("\n=== Different Character Sets ===")
test_cases = [
    ("racecar", "alphabetic"),
    ("12321", "numeric"),
    ("race a car", "with spaces"),
    ("Madam, I'm Adam", "with punctuation"),
    ("A man, a plan, a canal: Panama", "complex")
]

for text, description in test_cases:
    result = is_palindrome_comprehensive(text)
    print(f"{description}: '{text}' -> {result}")

"""
Explanation:
- Case-insensitive comparison converts to lowercase
- Two pointers approach compares characters from both ends
- Regular expressions remove non-alphabetic characters
- Stack approach uses LIFO principle for comparison
- Recursive method calls itself with smaller string
- Comprehensive method handles all special characters
- All methods handle edge cases like empty strings
- Two pointers method is most efficient for large strings
"""

