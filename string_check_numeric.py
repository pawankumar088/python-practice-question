"""
Question 31: Check if String is Numeric
Write a Python program to check if a string represents a number.

Answer and Explanation:
We can use built-in methods, try-except blocks, or regular expressions to validate numeric strings.
"""

# Solution 1: Using isdigit() method
def is_numeric_isdigit(text):
    return text.isdigit()

# Solution 2: Using isnumeric() method
def is_numeric_isnumeric(text):
    return text.isnumeric()

# Solution 3: Using isdecimal() method
def is_numeric_isdecimal(text):
    return text.isdecimal()

# Solution 4: Using try-except with int()
def is_numeric_try_int(text):
    try:
        int(text)
        return True
    except ValueError:
        return False

# Solution 5: Using try-except with float()
def is_numeric_try_float(text):
    try:
        float(text)
        return True
    except ValueError:
        return False

# Solution 6: Using regular expressions
import re

def is_numeric_regex(text):
    # Matches integers and floats (including negative numbers)
    pattern = r'^-?\d+(\.\d+)?$'
    return bool(re.match(pattern, text))

# Solution 7: Check for specific number types
def check_number_type(text):
    try:
        # Try integer first
        int(text)
        return "integer"
    except ValueError:
        try:
            # Try float
            float(text)
            return "float"
        except ValueError:
            return "not a number"

# Solution 8: Comprehensive numeric check
def is_numeric_comprehensive(text):
    if not text or text.isspace():
        return False
    
    # Remove leading/trailing whitespace
    text = text.strip()
    
    # Check for empty string after stripping
    if not text:
        return False
    
    # Handle negative numbers
    if text.startswith('-'):
        text = text[1:]
    
    # Check if all remaining characters are digits or decimal point
    if text.count('.') > 1:
        return False
    
    return text.replace('.', '').isdigit()

# Test all solutions
test_strings = [
    "123",           # Integer
    "123.45",        # Float
    "-123",          # Negative integer
    "-123.45",       # Negative float
    "0",             # Zero
    "0.0",           # Zero float
    "abc",           # Non-numeric
    "12a",           # Mixed
    "",              # Empty
    "   ",           # Whitespace
    "  123  ",       # With spaces
    "1.2.3",         # Multiple decimal points
    "1e5",           # Scientific notation
    "∞",             # Unicode infinity
    "½",             # Unicode fraction
    "1,234",         # With comma
]

print("String | isdigit | isnumeric | isdecimal | try_int | try_float | regex | comprehensive")
print("-" * 95)

for text in test_strings:
    result1 = is_numeric_isdigit(text)
    result2 = is_numeric_isnumeric(text)
    result3 = is_numeric_isdecimal(text)
    result4 = is_numeric_try_int(text)
    result5 = is_numeric_try_float(text)
    result6 = is_numeric_regex(text)
    result7 = is_numeric_comprehensive(text)
    
    print(f"'{text:8s}' | {str(result1):7s} | {str(result2):9s} | {str(result3):8s} | {str(result4):7s} | {str(result5):8s} | {str(result6):5s} | {str(result7):12s}")

# Test number type detection
print("\n=== Number Type Detection ===")
for text in ["123", "123.45", "-123", "abc", "1e5"]:
    num_type = check_number_type(text)
    print(f"'{text}' -> {num_type}")

"""
Explanation:
- isdigit() checks if all characters are digits (0-9)
- isnumeric() checks for Unicode numeric characters (includes fractions, etc.)
- isdecimal() checks for decimal digits only
- try-except with int()/float() handles conversion errors gracefully
- Regular expressions provide pattern matching for complex formats
- Comprehensive method handles edge cases like whitespace and multiple decimal points
- Different methods have different behaviors with Unicode and special characters
- try-except approach is most flexible for various number formats
"""

