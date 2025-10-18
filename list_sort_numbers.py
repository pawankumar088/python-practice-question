"""
Question 24: Sort List of Numbers
Write a Python program to sort a list of numbers in ascending and descending order.

Answer and Explanation:
We can use built-in sorting methods or implement sorting algorithms.
"""

# Solution 1: Using sorted() function (creates new list)
def sort_ascending_sorted(numbers):
    return sorted(numbers)

def sort_descending_sorted(numbers):
    return sorted(numbers, reverse=True)

# Solution 2: Using list.sort() method (modifies original)
def sort_ascending_inplace(numbers):
    numbers_copy = numbers.copy()  # Don't modify original
    numbers_copy.sort()
    return numbers_copy

def sort_descending_inplace(numbers):
    numbers_copy = numbers.copy()  # Don't modify original
    numbers_copy.sort(reverse=True)
    return numbers_copy

# Solution 3: Using bubble sort (educational)
def bubble_sort_ascending(numbers):
    arr = numbers.copy()
    n = len(arr)
    for i in range(n):
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
    return arr

def bubble_sort_descending(numbers):
    arr = numbers.copy()
    n = len(arr)
    for i in range(n):
        for j in range(0, n - i - 1):
            if arr[j] < arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
    return arr

# Solution 4: Using selection sort (educational)
def selection_sort_ascending(numbers):
    arr = numbers.copy()
    n = len(arr)
    for i in range(n):
        min_idx = i
        for j in range(i + 1, n):
            if arr[j] < arr[min_idx]:
                min_idx = j
        arr[i], arr[min_idx] = arr[min_idx], arr[i]
    return arr

# Solution 5: Custom sorting with key function
def sort_custom_key(numbers, key_func=None):
    if key_func is None:
        return sorted(numbers)
    return sorted(numbers, key=key_func)

# Test all solutions
test_lists = [
    [64, 34, 25, 12, 22, 11, 90],
    [5, 2, 8, 1, 9],
    [1],
    [],
    [3, 3, 3, 3],
    [-5, -2, -8, -1, -9]
]

for numbers in test_lists:
    print(f"Original: {numbers}")
    
    # Built-in sorting
    asc1 = sort_ascending_sorted(numbers)
    desc1 = sort_descending_sorted(numbers)
    print(f"Ascending (sorted): {asc1}")
    print(f"Descending (sorted): {desc1}")
    
    # In-place sorting
    asc2 = sort_ascending_inplace(numbers)
    desc2 = sort_descending_inplace(numbers)
    print(f"Ascending (inplace): {asc2}")
    print(f"Descending (inplace): {desc2}")
    
    # Bubble sort
    asc3 = bubble_sort_ascending(numbers)
    desc3 = bubble_sort_descending(numbers)
    print(f"Ascending (bubble): {asc3}")
    print(f"Descending (bubble): {desc3}")
    
    # Selection sort
    asc4 = selection_sort_ascending(numbers)
    print(f"Ascending (selection): {asc4}")
    
    # Custom sorting
    asc5 = sort_custom_key(numbers)
    desc5 = sort_custom_key(numbers, key=lambda x: -x)  # Negative for descending
    print(f"Ascending (custom): {asc5}")
    print(f"Descending (custom): {desc5}")
    print()

"""
Explanation:
- sorted() creates a new sorted list without modifying original
- list.sort() modifies the list in-place and returns None
- reverse=True parameter sorts in descending order
- Bubble sort compares adjacent elements and swaps if needed
- Selection sort finds minimum element and places it at beginning
- copy() creates a shallow copy to avoid modifying original list
- Custom key functions allow sorting by different criteria
- Built-in sorting is most efficient (Timsort algorithm)
- Educational algorithms help understand sorting concepts
"""

