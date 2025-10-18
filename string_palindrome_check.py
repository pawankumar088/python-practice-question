"""
Question 10: Check Palindrome
Write a Python program to check if a string is a palindrome.

Answer and Explanation:
A palindrome reads the same forwards and backwards (ignoring case and spaces).
"""

# Solution 1: Simple string reversal
def is_palindrome_simple(text):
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

# Solution 3: Using stack approach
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

# Test the functions
test_strings = ["racecar", "A man a plan a canal Panama", "hello", "Madam", "12321"]
for text in test_strings:
    result1 = is_palindrome_simple(text)
    result2 = is_palindrome_pointers(text)
    result3 = is_palindrome_stack(text)
    print(f"'{text}': {result1} (simple: {result1}, pointers: {result2}, stack: {result3})")

"""
Explanation:
- [::-1] reverses a string (slice with step -1)
- replace(" ", "") removes all spaces
- lower() converts to lowercase for case-insensitive comparison
- Two pointers approach compares characters from both ends
- Stack approach uses LIFO (Last In, First Out) principle
- // operator performs floor division
- pop() removes and returns the last element from a list
- All methods handle case and space variations
"""

