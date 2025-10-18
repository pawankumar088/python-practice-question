"""
Question 28: Find All Divisors of a Number
Write a Python program to find all divisors of a given number.

Answer and Explanation:
We iterate from 1 to the number and check which numbers divide it evenly.
"""

# Solution 1: Using loop (inefficient for large numbers)
def find_divisors_loop(n):
    if n <= 0:
        return []
    
    divisors = []
    for i in range(1, n + 1):
        if n % i == 0:
            divisors.append(i)
    return divisors

# Solution 2: Optimized approach (up to sqrt(n))
import math

def find_divisors_optimized(n):
    if n <= 0:
        return []
    
    divisors = []
    for i in range(1, int(math.sqrt(n)) + 1):
        if n % i == 0:
            divisors.append(i)
            # Add the corresponding divisor
            if i != n // i:
                divisors.append(n // i)
    
    return sorted(divisors)

# Solution 3: Using list comprehension
def find_divisors_comprehension(n):
    if n <= 0:
        return []
    
    return [i for i in range(1, n + 1) if n % i == 0]

# Solution 4: Using set to avoid duplicates
def find_divisors_set(n):
    if n <= 0:
        return []
    
    divisors = set()
    for i in range(1, int(math.sqrt(n)) + 1):
        if n % i == 0:
            divisors.add(i)
            divisors.add(n // i)
    
    return sorted(list(divisors))

# Solution 5: Generator function
def find_divisors_generator(n):
    if n <= 0:
        return
    
    for i in range(1, int(math.sqrt(n)) + 1):
        if n % i == 0:
            yield i
            if i != n // i:
                yield n // i

# Test all solutions
test_numbers = [12, 25, 36, 1, 0, -5, 100, 17]

for num in test_numbers:
    print(f"Divisors of {num}:")
    
    result1 = find_divisors_loop(num)
    result2 = find_divisors_optimized(num)
    result3 = find_divisors_comprehension(num)
    result4 = find_divisors_set(num)
    result5 = list(find_divisors_generator(num))
    
    print(f"  Loop: {result1}")
    print(f"  Optimized: {result2}")
    print(f"  Comprehension: {result3}")
    print(f"  Set: {result4}")
    print(f"  Generator: {result5}")
    print()

# Performance comparison for large number
import time

large_number = 1000000
print(f"Performance test for {large_number}:")

start = time.time()
divisors1 = find_divisors_loop(large_number)
time1 = time.time() - start

start = time.time()
divisors2 = find_divisors_optimized(large_number)
time2 = time.time() - start

print(f"Loop method: {time1:.4f} seconds, {len(divisors1)} divisors")
print(f"Optimized method: {time2:.4f} seconds, {len(divisors2)} divisors")

"""
Explanation:
- Divisors are numbers that divide evenly (remainder = 0)
- Loop method checks every number from 1 to n
- Optimized method only checks up to √n and adds both divisors
- List comprehension provides concise syntax
- Set avoids duplicate divisors for perfect squares
- Generator yields divisors one at a time (memory efficient)
- math.sqrt() calculates square root for optimization
- // operator performs floor division
- Optimized method is much faster for large numbers
"""

