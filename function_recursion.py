"""
Question 53: Recursive Functions
Write a Python program to implement recursive functions.

Answer and Explanation:
Recursion is when a function calls itself to solve smaller instances of the same problem.
"""

# Solution 1: Factorial using recursion
def factorial(n):
    # Base case: stop recursion
    if n <= 1:
        return 1
    # Recursive case: call function with smaller input
    return n * factorial(n - 1)

# Solution 2: Fibonacci sequence using recursion
def fibonacci(n):
    # Base cases
    if n <= 0:
        return 0
    if n == 1:
        return 1
    # Recursive case
    return fibonacci(n - 1) + fibonacci(n - 2)

# Solution 3: Sum of digits using recursion
def sum_digits(n):
    # Base case: single digit
    if n < 10:
        return n
    # Recursive case: last digit + sum of remaining digits
    return n % 10 + sum_digits(n // 10)

# Solution 4: Reverse string using recursion
def reverse_string(s):
    # Base case: empty or single character string
    if len(s) <= 1:
        return s
    # Recursive case: last character + reverse of rest
    return s[-1] + reverse_string(s[:-1])

# Solution 5: Binary search using recursion
def binary_search(arr, target, left=0, right=None):
    if right is None:
        right = len(arr) - 1
    
    # Base case: element not found
    if left > right:
        return -1
    
    # Calculate middle index
    mid = (left + right) // 2
    
    # Base case: element found
    if arr[mid] == target:
        return mid
    
    # Recursive cases: search left or right half
    if arr[mid] > target:
        return binary_search(arr, target, left, mid - 1)
    else:
        return binary_search(arr, target, mid + 1, right)

# Solution 6: Tower of Hanoi using recursion
def tower_of_hanoi(n, source, destination, auxiliary):
    if n == 1:
        print(f"Move disk 1 from {source} to {destination}")
        return
    
    # Move n-1 disks from source to auxiliary
    tower_of_hanoi(n - 1, source, auxiliary, destination)
    
    # Move largest disk from source to destination
    print(f"Move disk {n} from {source} to {destination}")
    
    # Move n-1 disks from auxiliary to destination
    tower_of_hanoi(n - 1, auxiliary, destination, source)

# Solution 7: Power function using recursion
def power(base, exponent):
    # Base case: any number to power 0 is 1
    if exponent == 0:
        return 1
    # Base case: any number to power 1 is itself
    if exponent == 1:
        return base
    # Recursive case: base * base^(exponent-1)
    return base * power(base, exponent - 1)

# Solution 8: Count occurrences using recursion
def count_occurrences(lst, target):
    # Base case: empty list
    if not lst:
        return 0
    
    # Recursive case: check first element + count in rest
    if lst[0] == target:
        return 1 + count_occurrences(lst[1:], target)
    else:
        return count_occurrences(lst[1:], target)

# Solution 9: Flatten nested list using recursion
def flatten_list(nested_list):
    result = []
    for item in nested_list:
        if isinstance(item, list):
            result.extend(flatten_list(item))
        else:
            result.append(item)
    return result

# Solution 10: GCD using recursion (Euclidean algorithm)
def gcd(a, b):
    # Base case: if b is 0, GCD is a
    if b == 0:
        return a
    # Recursive case: GCD(a, b) = GCD(b, a % b)
    return gcd(b, a % b)

# Test the functions
print("=== Testing Recursive Functions ===")

# Factorial
print(f"Factorial of 5: {factorial(5)}")
print(f"Factorial of 0: {factorial(0)}")

# Fibonacci
print(f"\nFibonacci sequence:")
for i in range(10):
    print(f"F({i}) = {fibonacci(i)}")

# Sum of digits
number = 12345
print(f"\nSum of digits of {number}: {sum_digits(number)}")

# Reverse string
text = "Hello, World!"
print(f"Reverse of '{text}': '{reverse_string(text)}'")

# Binary search
sorted_array = [1, 3, 5, 7, 9, 11, 13, 15, 17, 19]
target = 7
index = binary_search(sorted_array, target)
print(f"\nBinary search for {target} in {sorted_array}: index {index}")

# Tower of Hanoi
print(f"\nTower of Hanoi with 3 disks:")
tower_of_hanoi(3, 'A', 'C', 'B')

# Power function
print(f"\nPower of 2^5: {power(2, 5)}")
print(f"Power of 3^4: {power(3, 4)}")

# Count occurrences
numbers = [1, 2, 3, 2, 4, 2, 5, 2]
target_num = 2
count = count_occurrences(numbers, target_num)
print(f"\nCount of {target_num} in {numbers}: {count}")

# Flatten list
nested = [1, [2, 3], [4, [5, 6]], 7, [8, 9, [10]]]
flattened = flatten_list(nested)
print(f"Flattened {nested}: {flattened}")

# GCD
print(f"\nGCD of 48 and 18: {gcd(48, 18)}")
print(f"GCD of 100 and 25: {gcd(100, 25)}")

"""
Explanation:
- Base case stops the recursion (prevents infinite recursion)
- Recursive case calls function with smaller input
- Each recursive call should move closer to base case
- Recursion uses call stack to store function calls
- Recursive solutions are often more elegant but can be less efficient
- Tail recursion optimization can improve performance
- Some problems are naturally recursive (tree traversal, divide and conquer)
- Recursion depth is limited by stack size
- Memoization can optimize recursive functions
- Iterative solutions often use less memory than recursive ones
"""
