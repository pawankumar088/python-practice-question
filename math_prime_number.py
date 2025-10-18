"""
Question 7: Check Prime Number
Write a Python program to check if a number is prime.

Answer and Explanation:
A prime number is only divisible by 1 and itself. We check divisibility up to √n.
"""

import math

def is_prime(n):
    # Handle edge cases
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    
    # Check odd divisors up to sqrt(n)
    for i in range(3, int(math.sqrt(n)) + 1, 2):
        if n % i == 0:
            return False
    return True

# Optimized version
def is_prime_optimized(n):
    if n < 2:
        return False
    if n == 2 or n == 3:
        return True
    if n % 2 == 0 or n % 3 == 0:
        return False
    
    # Check divisors of form 6k ± 1
    i = 5
    while i * i <= n:
        if n % i == 0 or n % (i + 2) == 0:
            return False
        i += 6
    return True

# Test the functions
test_numbers = [2, 3, 4, 5, 17, 25, 29, 97, 100]
for num in test_numbers:
    result1 = is_prime(num)
    result2 = is_prime_optimized(num)
    print(f"{num}: Prime = {result1} (optimized: {result2})")

"""
Explanation:
- Prime numbers are only divisible by 1 and themselves
- We only need to check divisors up to √n (square root)
- Even numbers > 2 are not prime
- math.sqrt() calculates square root
- range(start, stop, step) generates numbers with step size
- Early return improves efficiency
- Optimized version uses mathematical properties of primes
"""

