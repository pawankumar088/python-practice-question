"""
Question 9: Generate Fibonacci Sequence
Write a Python program to generate the Fibonacci sequence up to n terms.

Answer and Explanation:
Fibonacci sequence: 0, 1, 1, 2, 3, 5, 8, 13... where each number is the sum of the two preceding ones.
"""

# Solution 1: Using loop
def fibonacci_loop(n):
    if n <= 0:
        return []
    elif n == 1:
        return [0]
    elif n == 2:
        return [0, 1]
    
    fib_sequence = [0, 1]
    for i in range(2, n):
        next_term = fib_sequence[i-1] + fib_sequence[i-2]
        fib_sequence.append(next_term)
    return fib_sequence

# Solution 2: Using recursion (inefficient for large n)
def fibonacci_recursive(n):
    if n <= 0:
        return []
    elif n == 1:
        return [0]
    elif n == 2:
        return [0, 1]
    
    def fib_term(k):
        if k <= 1:
            return k
        return fib_term(k-1) + fib_term(k-2)
    
    return [fib_term(i) for i in range(n)]

# Solution 3: Using generator (memory efficient)
def fibonacci_generator(n):
    a, b = 0, 1
    for _ in range(n):
        yield a
        a, b = b, a + b

# Test the solutions
n = 10
print(f"Fibonacci sequence of {n} terms:")

# Method 1
sequence1 = fibonacci_loop(n)
print(f"Loop method: {sequence1}")

# Method 2
sequence2 = fibonacci_recursive(n)
print(f"Recursive method: {sequence2}")

# Method 3
sequence3 = list(fibonacci_generator(n))
print(f"Generator method: {sequence3}")

"""
Explanation:
- Fibonacci sequence starts with 0, 1
- Each subsequent number is the sum of previous two
- Loop method is most efficient for large sequences
- Recursive method is elegant but inefficient (exponential time)
- Generator uses yield to create memory-efficient sequences
- List comprehension [fib_term(i) for i in range(n)] creates lists
- Generators are lazy and only compute values when needed
"""

