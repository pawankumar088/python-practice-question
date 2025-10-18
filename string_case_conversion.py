"""
Question 19: Convert String to Uppercase/Lowercase
Write a Python program to convert a string to uppercase and lowercase.

Answer and Explanation:
We can use built-in string methods to change the case of characters.
"""

# Solution 1: Using upper() and lower() methods
def convert_case_basic(text):
    return {
        'original': text,
        'uppercase': text.upper(),
        'lowercase': text.lower()
    }

# Solution 2: Using swapcase() method
def convert_case_swap(text):
    return {
        'original': text,
        'swapcase': text.swapcase()
    }

# Solution 3: Using title() and capitalize() methods
def convert_case_title(text):
    return {
        'original': text,
        'title': text.title(),
        'capitalize': text.capitalize()
    }

# Solution 4: Custom case conversion
def convert_case_custom(text):
    result = ""
    for char in text:
        if char.islower():
            result += char.upper()
        elif char.isupper():
            result += char.lower()
        else:
            result += char
    return result

# Solution 5: Using casefold() for Unicode case folding
def convert_case_fold(text):
    return {
        'original': text,
        'casefold': text.casefold()
    }

# Test all solutions
test_strings = [
    "Hello World",
    "python programming",
    "PYTHON PROGRAMMING",
    "MiXeD cAsE",
    "123 numbers",
    "Hello, World!",
    "café"
]

for text in test_strings:
    print(f"Original: '{text}'")
    
    # Basic conversion
    basic = convert_case_basic(text)
    print(f"  Uppercase: '{basic['uppercase']}'")
    print(f"  Lowercase: '{basic['lowercase']}'")
    
    # Swap case
    swap = convert_case_swap(text)
    print(f"  Swapcase: '{swap['swapcase']}'")
    
    # Title and capitalize
    title = convert_case_title(text)
    print(f"  Title: '{title['title']}'")
    print(f"  Capitalize: '{title['capitalize']}'")
    
    # Custom conversion
    custom = convert_case_custom(text)
    print(f"  Custom: '{custom}'")
    
    # Case fold
    fold = convert_case_fold(text)
    print(f"  Casefold: '{fold['casefold']}'")
    print()

"""
Explanation:
- upper() converts all characters to uppercase
- lower() converts all characters to lowercase
- swapcase() swaps the case of each character
- title() capitalizes the first letter of each word
- capitalize() capitalizes only the first character
- casefold() performs Unicode case folding (stronger than lower())
- islower() and isupper() check character case
- Custom method manually handles each character
- All methods preserve non-alphabetic characters
"""

