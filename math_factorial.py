"""
Question 8: Calculate Factorial
Write a Python program to calculate the factorial of a number.

Answer and Explanation:
Factorial of n (n!) is the product of all positive integers from 1 to n.
"""

# Solution 1: Using loop
def factorial_loop(n):
    if n < 0:
        return "Factorial not defined for negative numbers"
    if n == 0 or n == 1:
        return 1
    
    result = 1
    for i in range(1, n + 1):
        result *= i
    return result

# Solution 2: Using recursion
def factorial_recursive(n):
    if n < 0:
        return "Factorial not defined for negative numbers"
    if n == 0 or n == 1:
        return 1
    return n * factorial_recursive(n - 1)

# Solution 3: Using built-in math.factorial
import math

def factorial_builtin(n):
    if n < 0:
        return "Factorial not defined for negative numbers"
    return math.factorial(n)

# Test all solutions
test_numbers = [0, 1, 5, 7, 10]
for num in test_numbers:
    result1 = factorial_loop(num)
    result2 = factorial_recursive(num)
    result3 = factorial_builtin(num)
    print(f"{num}! = {result1} (loop: {result1}, recursive: {result2}, builtin: {result3})")

"""
Explanation:
- Factorial of 0 and 1 is 1 (base case)
- Loop approach: multiply numbers from 1 to n
- Recursive approach: n! = n × (n-1)!
- math.factorial() is the most efficient built-in solution
- *= operator is shorthand for result = result * i
- Recursion uses function calling itself with smaller input
- Base case prevents infinite recursion
"""

