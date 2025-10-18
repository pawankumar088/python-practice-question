"""
Question 37: Check if String Contains Only Digits
Write a Python program to check if a string contains only digits.

Answer and Explanation:
We can use built-in methods, regular expressions, or loops to validate digit-only strings.
"""

# Solution 1: Using isdigit() method
def is_digits_isdigit(text):
    return text.isdigit()

# Solution 2: Using isnumeric() method
def is_digits_isnumeric(text):
    return text.isnumeric()

# Solution 3: Using isdecimal() method
def is_digits_isdecimal(text):
    return text.isdecimal()

# Solution 4: Using regular expressions
import re

def is_digits_regex(text):
    return bool(re.match(r'^\d+$', text))

# Solution 5: Using loop
def is_digits_loop(text):
    if not text:
        return False
    for char in text:
        if not char.isdigit():
            return False
    return True

# Solution 6: Using all() function
def is_digits_all(text):
    return bool(text) and all(char.isdigit() for char in text)

# Solution 7: Using try-except with int()
def is_digits_try_int(text):
    try:
        int(text)
        return True
    except ValueError:
        return False

# Solution 8: Check for specific digit ranges
def is_digits_range(text, min_val=0, max_val=9):
    if not text:
        return False
    for char in text:
        if not (min_val <= int(char) <= max_val):
            return False
    return True

# Solution 9: Handle negative numbers
def is_digits_with_negative(text):
    if not text:
        return False
    if text.startswith('-'):
        text = text[1:]
    return text.isdigit()

# Test all solutions
test_strings = [
    "123",           # Valid digits
    "0",             # Single digit
    "12345",         # Multiple digits
    "",              # Empty string
    "12a",           # Mixed
    "abc",           # No digits
    "12.34",         # Decimal
    "-123",          # Negative
    " 123 ",         # With spaces
    "½",             # Unicode fraction
    "∞",             # Unicode infinity
    "1,234",         # With comma
    "0x123",         # Hexadecimal
    "1e5",           # Scientific notation
]

print("String | isdigit | isnumeric | isdecimal | regex | loop | all() | try_int")
print("-" * 85)

for text in test_strings:
    result1 = is_digits_isdigit(text)
    result2 = is_digits_isnumeric(text)
    result3 = is_digits_isdecimal(text)
    result4 = is_digits_regex(text)
    result5 = is_digits_loop(text)
    result6 = is_digits_all(text)
    result7 = is_digits_try_int(text)
    
    print(f"'{text:8s}' | {str(result1):7s} | {str(result2):9s} | {str(result3):8s} | {str(result4):5s} | {str(result5):4s} | {str(result6):5s} | {str(result7):7s}")

# Test specific digit ranges
print("\n=== Digit Range Check ===")
for text in ["123", "456", "789", "012"]:
    result = is_digits_range(text, 0, 9)
    print(f"'{text}' contains only digits 0-9: {result}")

# Test negative numbers
print("\n=== Negative Number Check ===")
for text in ["123", "-123", "--123", "123-"]:
    result = is_digits_with_negative(text)
    print(f"'{text}' is digits (with negative): {result}")

# Performance comparison
import time

large_text = "1234567890" * 1000

print(f"\n=== Performance Test (text length: {len(large_text)}) ===")

start = time.time()
result1 = is_digits_isdigit(large_text)
time1 = time.time() - start

start = time.time()
result2 = is_digits_regex(large_text)
time2 = time.time() - start

start = time.time()
result3 = is_digits_loop(large_text)
time3 = time.time() - start

start = time.time()
result4 = is_digits_all(large_text)
time4 = time.time() - start

print(f"isdigit() method: {time1:.6f} seconds, result: {result1}")
print(f"regex method: {time2:.6f} seconds, result: {result2}")
print(f"loop method: {time3:.6f} seconds, result: {result3}")
print(f"all() method: {time4:.6f} seconds, result: {result4}")

# Check for specific digit patterns
print("\n=== Specific Digit Patterns ===")
patterns = [
    (r'^\d{3}$', "Exactly 3 digits"),
    (r'^\d{1,5}$', "1 to 5 digits"),
    (r'^[1-9]\d*$', "Positive integer (no leading zeros)"),
    (r'^0\d*$', "Number starting with 0"),
]

test_numbers = ["123", "1234", "0123", "0", "12345", "123456"]

for pattern, description in patterns:
    print(f"\n{description}:")
    for num in test_numbers:
        match = bool(re.match(pattern, num))
        print(f"  '{num}': {match}")

"""
Explanation:
- isdigit() checks for ASCII digits (0-9)
- isnumeric() checks for Unicode numeric characters (includes fractions, etc.)
- isdecimal() checks for decimal digits only
- Regular expressions provide pattern matching for complex validation
- Loop method manually checks each character
- all() function with generator expression is concise
- try-except with int() handles conversion errors
- Different methods have different behaviors with Unicode and edge cases
- isdigit() is most efficient for simple digit validation
"""

