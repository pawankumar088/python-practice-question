"""
Question 52: Basic Function Definition
Write a Python program to create and use basic functions.

Answer and Explanation:
Functions are reusable blocks of code that perform specific tasks.
"""

# Solution 1: Simple function without parameters
def greet():
    return "Hello, World!"

# Solution 2: Function with parameters
def add_numbers(a, b):
    return a + b

# Solution 3: Function with default parameters
def greet_person(name, greeting="Hello"):
    return f"{greeting}, {name}!"

# Solution 4: Function with multiple return values
def get_name_and_age():
    name = "Alice"
    age = 25
    return name, age  # Returns tuple

# Solution 5: Function with variable arguments
def sum_all(*numbers):
    total = 0
    for num in numbers:
        total += num
    return total

# Solution 6: Function with keyword arguments
def create_profile(name, **kwargs):
    profile = {"name": name}
    profile.update(kwargs)
    return profile

# Solution 7: Function with type hints
def calculate_area(length: float, width: float) -> float:
    return length * width

# Solution 8: Lambda function (anonymous function)
square = lambda x: x ** 2

# Solution 9: Function as parameter
def apply_operation(x, y, operation):
    return operation(x, y)

# Solution 10: Nested function
def outer_function(x):
    def inner_function(y):
        return x + y
    return inner_function

# Test the functions
print("=== Testing Basic Functions ===")

# Simple function
print(f"Greet: {greet()}")

# Function with parameters
result = add_numbers(5, 3)
print(f"Add numbers: {result}")

# Function with default parameters
print(f"Default greeting: {greet_person('Bob')}")
print(f"Custom greeting: {greet_person('Charlie', 'Hi')}")

# Multiple return values
name, age = get_name_and_age()
print(f"Name: {name}, Age: {age}")

# Variable arguments
total = sum_all(1, 2, 3, 4, 5)
print(f"Sum of all numbers: {total}")

# Keyword arguments
profile = create_profile("David", age=30, city="New York", job="Developer")
print(f"Profile: {profile}")

# Type hints
area = calculate_area(5.5, 3.2)
print(f"Area: {area}")

# Lambda function
print(f"Square of 4: {square(4)}")

# Function as parameter
add = lambda x, y: x + y
multiply = lambda x, y: x * y

result1 = apply_operation(5, 3, add)
result2 = apply_operation(5, 3, multiply)
print(f"Add operation: {result1}")
print(f"Multiply operation: {result2}")

# Nested function
add_five = outer_function(5)
result = add_five(3)
print(f"Nested function result: {result}")

# Solution 11: Function with docstring
def fibonacci(n):
    """
    Calculate the nth Fibonacci number.
    
    Args:
        n (int): The position in the Fibonacci sequence
        
    Returns:
        int: The nth Fibonacci number
        
    Raises:
        ValueError: If n is negative
    """
    if n < 0:
        raise ValueError("n must be non-negative")
    if n <= 1:
        return n
    return fibonacci(n-1) + fibonacci(n-2)

# Test fibonacci function
print(f"\n=== Fibonacci Sequence ===")
for i in range(10):
    print(f"F({i}) = {fibonacci(i)}")

# Solution 12: Function with global variable
counter = 0

def increment_counter():
    global counter
    counter += 1
    return counter

print(f"\n=== Global Variable ===")
print(f"Counter: {increment_counter()}")
print(f"Counter: {increment_counter()}")
print(f"Counter: {increment_counter()}")

"""
Explanation:
- def keyword defines a function
- return statement exits function and returns value
- Parameters are variables that receive values
- Default parameters have values assigned
- *args collects positional arguments into tuple
- **kwargs collects keyword arguments into dictionary
- Type hints specify expected types (optional)
- Lambda functions are anonymous one-line functions
- Functions can be passed as parameters
- Nested functions can access outer function variables
- Docstrings document function purpose and usage
- global keyword modifies global variables
- Functions promote code reuse and organization
- Functions can return multiple values as tuple
- Functions can have side effects or be pure
"""
