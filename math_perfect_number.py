"""
Question 29: Check if Number is Perfect
Write a Python program to check if a number is a perfect number.

Answer and Explanation:
A perfect number is equal to the sum of its proper divisors (excluding itself).
"""

# Solution 1: Using loop to find divisors and sum
def is_perfect_loop(n):
    if n <= 0:
        return False
    
    divisors_sum = 0
    for i in range(1, n):
        if n % i == 0:
            divisors_sum += i
    
    return divisors_sum == n

# Solution 2: Optimized approach using square root
import math

def is_perfect_optimized(n):
    if n <= 0:
        return False
    
    divisors_sum = 1  # 1 is always a divisor
    for i in range(2, int(math.sqrt(n)) + 1):
        if n % i == 0:
            divisors_sum += i
            if i != n // i:  # Avoid adding square root twice
                divisors_sum += n // i
    
    return divisors_sum == n

# Solution 3: Using list comprehension
def is_perfect_comprehension(n):
    if n <= 0:
        return False
    
    proper_divisors = [i for i in range(1, n) if n % i == 0]
    return sum(proper_divisors) == n

# Solution 4: Using generator expression
def is_perfect_generator(n):
    if n <= 0:
        return False
    
    return sum(i for i in range(1, n) if n % i == 0) == n

# Solution 5: Check known perfect numbers
def is_perfect_known(n):
    # First few perfect numbers: 6, 28, 496, 8128, 33550336
    known_perfects = {6, 28, 496, 8128, 33550336}
    return n in known_perfects

# Test all solutions
test_numbers = [6, 28, 496, 8128, 12, 25, 1, 0, -5, 33550336]

print("Number | Loop | Optimized | Comprehension | Generator | Known")
print("-" * 65)

for num in test_numbers:
    result1 = is_perfect_loop(num)
    result2 = is_perfect_optimized(num)
    result3 = is_perfect_comprehension(num)
    result4 = is_perfect_generator(num)
    result5 = is_perfect_known(num)
    
    print(f"{num:6d} | {str(result1):4s} | {str(result2):9s} | {str(result3):12s} | {str(result4):9s} | {str(result5):5s}")

# Find perfect numbers in a range
print("\nPerfect numbers from 1 to 10000:")
perfect_numbers = []
for i in range(1, 10001):
    if is_perfect_optimized(i):
        perfect_numbers.append(i)

print(f"Found: {perfect_numbers}")

# Verify with known formula (2^(p-1) * (2^p - 1) where 2^p - 1 is prime)
print("\nVerification using known formula:")
def is_perfect_formula(n):
    # Check if n follows the form 2^(p-1) * (2^p - 1)
    for p in range(2, 20):  # Check for small values of p
        mersenne = 2**p - 1
        if is_prime(mersenne):  # Mersenne prime
            perfect = 2**(p-1) * mersenne
            if perfect == n:
                return True
    return False

def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True

for num in [6, 28, 496, 8128]:
    print(f"{num}: {is_perfect_formula(num)}")

"""
Explanation:
- Perfect numbers equal the sum of their proper divisors
- Proper divisors exclude the number itself
- Loop method checks all numbers from 1 to n-1
- Optimized method only checks up to √n
- List comprehension creates list of divisors then sums
- Generator expression sums divisors without storing list
- Known perfect numbers are rare and follow specific formula
- Mersenne primes (2^p - 1) generate perfect numbers
- All methods handle edge cases like negative numbers
"""

