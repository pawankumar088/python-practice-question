"""
Question 25: Find Second Largest Number
Write a Python program to find the second largest number in a list.

Answer and Explanation:
We can sort the list, use loops, or find the maximum twice to get the second largest.
"""

# Solution 1: Using sorting
def second_largest_sort(numbers):
    if len(numbers) < 2:
        return None
    
    # Remove duplicates and sort
    unique_numbers = list(set(numbers))
    if len(unique_numbers) < 2:
        return None
    
    unique_numbers.sort(reverse=True)
    return unique_numbers[1]

# Solution 2: Using two passes (find max twice)
def second_largest_two_passes(numbers):
    if len(numbers) < 2:
        return None
    
    # First pass: find maximum
    max_num = max(numbers)
    
    # Second pass: find maximum excluding the first max
    second_max = None
    for num in numbers:
        if num != max_num:
            if second_max is None or num > second_max:
                second_max = num
    
    return second_max

# Solution 3: Using single pass with two variables
def second_largest_single_pass(numbers):
    if len(numbers) < 2:
        return None
    
    first_max = second_max = float('-inf')
    
    for num in numbers:
        if num > first_max:
            second_max = first_max
            first_max = num
        elif num > second_max and num != first_max:
            second_max = num
    
    return second_max if second_max != float('-inf') else None

# Solution 4: Using heapq (nlargest)
import heapq

def second_largest_heapq(numbers):
    if len(numbers) < 2:
        return None
    
    # Get two largest numbers
    two_largest = heapq.nlargest(2, set(numbers))
    return two_largest[1] if len(two_largest) > 1 else None

# Solution 5: Using collections.Counter
from collections import Counter

def second_largest_counter(numbers):
    if len(numbers) < 2:
        return None
    
    # Count occurrences and get unique numbers
    counter = Counter(numbers)
    unique_numbers = list(counter.keys())
    
    if len(unique_numbers) < 2:
        return None
    
    unique_numbers.sort(reverse=True)
    return unique_numbers[1]

# Test all solutions
test_lists = [
    [1, 2, 3, 4, 5],
    [5, 2, 8, 1, 9],
    [1, 1, 1, 1],
    [1, 2],
    [1],
    [],
    [10, 5, 8, 20, 15],
    [5, 5, 5, 2, 2, 1]
]

for numbers in test_lists:
    result1 = second_largest_sort(numbers)
    result2 = second_largest_two_passes(numbers)
    result3 = second_largest_single_pass(numbers)
    result4 = second_largest_heapq(numbers)
    result5 = second_largest_counter(numbers)
    
    print(f"List: {numbers}")
    print(f"Second largest: {result1} (sort: {result1}, two_passes: {result2}, single_pass: {result3}, heapq: {result4}, counter: {result5})")
    print()

"""
Explanation:
- Sorting approach removes duplicates and gets second element
- Two passes method finds max, then finds max excluding first max
- Single pass method tracks first and second max simultaneously
- heapq.nlargest() efficiently finds n largest elements
- Counter approach handles duplicates and gets unique values
- float('-inf') represents negative infinity for initialization
- All methods handle edge cases like duplicates and insufficient elements
- Single pass method is most efficient for large lists
"""

