"""
Question 30: Generate Random Number
Write a Python program to generate random numbers within a specified range.

Answer and Explanation:
We can use the random module to generate random integers, floats, and make random choices.
"""

import random

# Solution 1: Generate random integer in range
def random_integer(min_val, max_val):
    return random.randint(min_val, max_val)

# Solution 2: Generate random float in range
def random_float(min_val, max_val):
    return random.uniform(min_val, max_val)

# Solution 3: Generate multiple random numbers
def random_numbers_list(count, min_val, max_val):
    return [random.randint(min_val, max_val) for _ in range(count)]

# Solution 4: Generate random float list
def random_float_list(count, min_val, max_val):
    return [random.uniform(min_val, max_val) for _ in range(count)]

# Solution 5: Random choice from list
def random_choice_from_list(items):
    return random.choice(items)

# Solution 6: Random sample (without replacement)
def random_sample_from_list(items, sample_size):
    return random.sample(items, min(sample_size, len(items)))

# Solution 7: Shuffle a list
def shuffle_list(items):
    shuffled = items.copy()
    random.shuffle(shuffled)
    return shuffled

# Solution 8: Generate random string
def random_string(length, characters="abcdefghijklmnopqrstuvwxyz"):
    return ''.join(random.choice(characters) for _ in range(length))

# Solution 9: Weighted random choice
def weighted_random_choice(items, weights):
    return random.choices(items, weights=weights, k=1)[0]

# Test all solutions
print("=== Random Integer ===")
for _ in range(5):
    print(f"Random integer (1-10): {random_integer(1, 10)}")

print("\n=== Random Float ===")
for _ in range(5):
    print(f"Random float (0-1): {random_float(0, 1):.3f}")

print("\n=== Random Numbers List ===")
print(f"5 random integers (1-100): {random_numbers_list(5, 1, 100)}")
print(f"3 random floats (0-10): {[f'{x:.2f}' for x in random_float_list(3, 0, 10)]}")

print("\n=== Random Choice ===")
colors = ['red', 'blue', 'green', 'yellow', 'purple']
print(f"Random color: {random_choice_from_list(colors)}")

print("\n=== Random Sample ===")
print(f"3 random colors: {random_sample_from_list(colors, 3)}")

print("\n=== Shuffle List ===")
original = [1, 2, 3, 4, 5]
print(f"Original: {original}")
print(f"Shuffled: {shuffle_list(original)}")

print("\n=== Random String ===")
print(f"Random string (5 chars): {random_string(5)}")
print(f"Random string (10 chars, uppercase): {random_string(10, 'ABCDEFGHIJKLMNOPQRSTUVWXYZ')}")

print("\n=== Weighted Random Choice ===")
fruits = ['apple', 'banana', 'orange']
weights = [0.5, 0.3, 0.2]  # apple 50%, banana 30%, orange 20%
print("Weighted random choices:")
for _ in range(10):
    print(f"  {weighted_random_choice(fruits, weights)}")

# Set seed for reproducible results
print("\n=== Reproducible Results (seed=42) ===")
random.seed(42)
print(f"With seed 42: {random_integer(1, 100)}")
print(f"With seed 42: {random_integer(1, 100)}")

random.seed(42)  # Reset seed
print(f"Reset seed 42: {random_integer(1, 100)}")
print(f"Reset seed 42: {random_integer(1, 100)}")

"""
Explanation:
- random.randint(a, b) generates random integer in range [a, b]
- random.uniform(a, b) generates random float in range [a, b]
- List comprehensions create multiple random values
- random.choice() picks one element from a sequence
- random.sample() picks multiple elements without replacement
- random.shuffle() shuffles a list in-place
- random.choices() allows weighted selection
- random.seed() makes results reproducible
- All functions handle edge cases and provide flexibility
"""

