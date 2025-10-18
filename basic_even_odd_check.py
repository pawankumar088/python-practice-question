"""
Question 3: Check Even or Odd
Write a Python program to check if a number is even or odd.

Answer and Explanation:
We use the modulo operator (%) to check the remainder when dividing by 2.
"""

# Solution
def check_even_odd(number):
    if number % 2 == 0:
        return "Even"
    else:
        return "Odd"

# Test the function
test_numbers = [5, 8, 13, 20, 0]
for num in test_numbers:
    result = check_even_odd(num)
    print(f"{num} is {result}")

# Alternative one-liner approach
number = 7
result = "Even" if number % 2 == 0 else "Odd"
print(f"{number} is {result}")

"""
Explanation:
- % (modulo) operator returns the remainder of division
- Even numbers have remainder 0 when divided by 2
- Odd numbers have remainder 1 when divided by 2
- if-else statement provides conditional logic
- Ternary operator (value_if_true if condition else value_if_false) is a concise alternative
- Functions help organize and reuse code
"""