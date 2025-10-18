"""
Question 22: Find Length of String
Write a Python program to find the length of a string.

Answer and Explanation:
We can use the built-in len() function or implement our own length calculation.
"""

# Solution 1: Using built-in len() function
def string_length_builtin(text):
    return len(text)

# Solution 2: Using loop to count characters
def string_length_loop(text):
    count = 0
    for char in text:
        count += 1
    return count

# Solution 3: Using while loop
def string_length_while(text):
    count = 0
    index = 0
    while index < len(text):  # This defeats the purpose but shows the concept
        count += 1
        index += 1
    return count

# Solution 4: Using recursion
def string_length_recursive(text):
    if text == "":
        return 0
    return 1 + string_length_recursive(text[1:])

# Solution 5: Using enumerate
def string_length_enumerate(text):
    count = 0
    for index, char in enumerate(text):
        count = index + 1
    return count

# Solution 6: Using sum with generator
def string_length_sum(text):
    return sum(1 for char in text)

# Test all solutions
test_strings = [
    "Hello",
    "Python Programming",
    "",
    "a",
    "12345",
    "Hello, World!",
    "Special chars: @#$%^&*()"
]

for text in test_strings:
    result1 = string_length_builtin(text)
    result2 = string_length_loop(text)
    result3 = string_length_while(text)
    result4 = string_length_recursive(text)
    result5 = string_length_enumerate(text)
    result6 = string_length_sum(text)
    print(f"String: '{text}'")
    print(f"Length: {result1} (builtin: {result1}, loop: {result2}, while: {result3}, recursive: {result4}, enumerate: {result5}, sum: {result6})")
    print()

"""
Explanation:
- len() is the most efficient and Pythonic way
- Loop method counts each character manually
- While loop uses index-based iteration
- Recursive method calls itself with smaller string
- enumerate() provides index and value pairs
- sum() with generator expression counts characters
- All methods handle empty strings and special characters
- len() is optimized at the C level and fastest
- Recursive method has O(n) space complexity due to call stack
"""

