"""
Question 12: Reverse a String
Write a Python program to reverse a string.

Answer and Explanation:
We can reverse a string using slicing, loops, or built-in functions.
"""

# Solution 1: Using string slicing
def reverse_slicing(text):
    return text[::-1]

# Solution 2: Using loop
def reverse_loop(text):
    reversed_text = ""
    for char in text:
        reversed_text = char + reversed_text
    return reversed_text

# Solution 3: Using reversed() function
def reverse_reversed(text):
    return "".join(reversed(text))

# Solution 4: Using recursion
def reverse_recursive(text):
    if len(text) <= 1:
        return text
    return reverse_recursive(text[1:]) + text[0]

# Solution 5: Using list and join
def reverse_list(text):
    char_list = list(text)
    char_list.reverse()
    return "".join(char_list)

# Test all solutions
test_strings = ["hello", "Python", "12345", "a", ""]
for text in test_strings:
    result1 = reverse_slicing(text)
    result2 = reverse_loop(text)
    result3 = reverse_reversed(text)
    result4 = reverse_recursive(text)
    result5 = reverse_list(text)
    print(f"'{text}' -> '{result1}' (slicing: {result1}, loop: {result2}, reversed: {result3}, recursive: {result4}, list: {result5})")

"""
Explanation:
- [::-1] is the most Pythonic way to reverse a string
- Loop method builds reversed string character by character
- reversed() returns a reverse iterator
- join() concatenates characters from an iterable
- Recursive method uses function calling itself with smaller input
- list() converts string to list, reverse() modifies list in-place
- All methods handle empty strings and single characters
- Slicing is the most efficient and readable approach
"""

