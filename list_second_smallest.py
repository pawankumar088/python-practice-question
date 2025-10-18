"""
Question 42: Find Second Smallest Number
Write a Python program to find the second smallest number in a list.

Answer and Explanation:
We can sort the list, use loops, or find the minimum twice to get the second smallest.
"""

# Solution 1: Using sorting
def second_smallest_sort(numbers):
    if len(numbers) < 2:
        return None
    
    # Remove duplicates and sort
    unique_numbers = list(set(numbers))
    if len(unique_numbers) < 2:
        return None
    
    unique_numbers.sort()
    return unique_numbers[1]

# Solution 2: Using two passes (find min twice)
def second_smallest_two_passes(numbers):
    if len(numbers) < 2:
        return None
    
    # First pass: find minimum
    min_num = min(numbers)
    
    # Second pass: find minimum excluding the first min
    second_min = None
    for num in numbers:
        if num != min_num:
            if second_min is None or num < second_min:
                second_min = num
    
    return second_min

# Solution 3: Using single pass with two variables
def second_smallest_single_pass(numbers):
    if len(numbers) < 2:
        return None
    
    first_min = second_min = float('inf')
    
    for num in numbers:
        if num < first_min:
            second_min = first_min
            first_min = num
        elif num < second_min and num != first_min:
            second_min = num
    
    return second_min if second_min != float('inf') else None

# Solution 4: Using heapq (nsmallest)
import heapq

def second_smallest_heapq(numbers):
    if len(numbers) < 2:
        return None
    
    # Get two smallest numbers
    two_smallest = heapq.nsmallest(2, set(numbers))
    return two_smallest[1] if len(two_smallest) > 1 else None

# Solution 5: Using collections.Counter
from collections import Counter

def second_smallest_counter(numbers):
    if len(numbers) < 2:
        return None
    
    # Count occurrences and get unique numbers
    counter = Counter(numbers)
    unique_numbers = list(counter.keys())
    
    if len(unique_numbers) < 2:
        return None
    
    unique_numbers.sort()
    return unique_numbers[1]

# Solution 6: Handle duplicates properly
def second_smallest_with_duplicates(numbers):
    if len(numbers) < 2:
        return None
    
    # Find minimum
    min_num = min(numbers)
    
    # Find second minimum (can be same as first if duplicates exist)
    second_min = None
    for num in numbers:
        if num >= min_num:
            if second_min is None or num < second_min:
                second_min = num
    
    return second_min if second_min != min_num else None

# Test all solutions
test_lists = [
    [1, 2, 3, 4, 5],
    [5, 2, 8, 1, 9],
    [1, 1, 1, 1],
    [1, 2],
    [1],
    [],
    [10, 5, 8, 20, 15],
    [5, 5, 5, 2, 2, 1],
    [-1, -5, -3, -9],
    [0, 0, 1, 1, 2, 2]
]

print("List | sort | two_passes | single_pass | heapq | counter | with_duplicates")
print("-" * 85)

for numbers in test_lists:
    result1 = second_smallest_sort(numbers)
    result2 = second_smallest_two_passes(numbers)
    result3 = second_smallest_single_pass(numbers)
    result4 = second_smallest_heapq(numbers)
    result5 = second_smallest_counter(numbers)
    result6 = second_smallest_with_duplicates(numbers)
    
    print(f"{str(numbers):20s} | {str(result1):4s} | {str(result2):10s} | {str(result3):11s} | {str(result4):5s} | {str(result5):7s} | {str(result6):15s}")

# Performance comparison
import time

large_list = list(range(1000, 0, -1))  # Reverse order

print(f"\n=== Performance Test (list size: {len(large_list)}) ===")

start = time.time()
result1 = second_smallest_sort(large_list)
time1 = time.time() - start

start = time.time()
result2 = second_smallest_two_passes(large_list)
time2 = time.time() - start

start = time.time()
result3 = second_smallest_single_pass(large_list)
time3 = time.time() - start

start = time.time()
result4 = second_smallest_heapq(large_list)
time4 = time.time() - start

print(f"Sort method: {time1:.6f} seconds, result: {result1}")
print(f"Two passes method: {time2:.6f} seconds, result: {result2}")
print(f"Single pass method: {time3:.6f} seconds, result: {result3}")
print(f"Heapq method: {time4:.6f} seconds, result: {result4}")

# Find second smallest with position
def second_smallest_with_position(numbers):
    if len(numbers) < 2:
        return None, -1
    
    # Find minimum
    min_num = min(numbers)
    min_pos = numbers.index(min_num)
    
    # Find second minimum
    second_min = None
    second_pos = -1
    
    for i, num in enumerate(numbers):
        if num != min_num:
            if second_min is None or num < second_min:
                second_min = num
                second_pos = i
    
    return second_min, second_pos

print("\n=== Second Smallest with Position ===")
for numbers in [[1, 2, 3, 4, 5], [5, 2, 8, 1, 9], [1, 1, 2, 2, 3]]:
    num, pos = second_smallest_with_position(numbers)
    print(f"List: {numbers}, Second smallest: {num} at position {pos}")

# Find all second smallest numbers (if duplicates exist)
def all_second_smallest(numbers):
    if len(numbers) < 2:
        return []
    
    # Find minimum
    min_num = min(numbers)
    
    # Find second minimum
    second_min = None
    for num in numbers:
        if num != min_num:
            if second_min is None or num < second_min:
                second_min = num
    
    # Return all occurrences of second minimum
    return [num for num in numbers if num == second_min]

print("\n=== All Second Smallest Numbers ===")
for numbers in [[1, 2, 3, 4, 5], [1, 1, 2, 2, 3], [5, 5, 2, 2, 1]]:
    all_second = all_second_smallest(numbers)
    print(f"List: {numbers}, All second smallest: {all_second}")

"""
Explanation:
- Sorting approach removes duplicates and gets second element
- Two passes method finds min, then finds min excluding first min
- Single pass method tracks first and second min simultaneously
- heapq.nsmallest() efficiently finds n smallest elements
- Counter approach handles duplicates and gets unique values
- float('inf') represents positive infinity for initialization
- All methods handle edge cases like duplicates and insufficient elements
- Single pass method is most efficient for large lists
"""

