"""
Question 33: Find Common Elements in Two Lists
Write a Python program to find common elements between two lists.

Answer and Explanation:
We can use sets, loops, or list comprehensions to find elements that exist in both lists.
"""

# Solution 1: Using set intersection
def common_elements_set(list1, list2):
    return list(set(list1) & set(list2))

# Solution 2: Using set intersection method
def common_elements_intersection(list1, list2):
    return list(set(list1).intersection(set(list2)))

# Solution 3: Using loop
def common_elements_loop(list1, list2):
    common = []
    for item in list1:
        if item in list2 and item not in common:
            common.append(item)
    return common

# Solution 4: Using list comprehension
def common_elements_comprehension(list1, list2):
    return [item for item in list1 if item in list2]

# Solution 5: Using list comprehension with set (removes duplicates)
def common_elements_comprehension_unique(list1, list2):
    return list(set([item for item in list1 if item in list2]))

# Solution 6: Preserve order and duplicates
def common_elements_ordered(list1, list2):
    common = []
    for item in list1:
        if item in list2:
            common.append(item)
    return common

# Solution 7: Using collections.Counter
from collections import Counter

def common_elements_counter(list1, list2):
    counter1 = Counter(list1)
    counter2 = Counter(list2)
    common = []
    for item in counter1:
        if item in counter2:
            # Add the minimum count of occurrences
            min_count = min(counter1[item], counter2[item])
            common.extend([item] * min_count)
    return common

# Solution 8: Find all common elements (including duplicates)
def common_elements_all(list1, list2):
    result = []
    list2_copy = list2.copy()
    for item in list1:
        if item in list2_copy:
            result.append(item)
            list2_copy.remove(item)  # Remove to handle duplicates
    return result

# Test all solutions
test_cases = [
    ([1, 2, 3, 4, 5], [4, 5, 6, 7, 8]),
    ([1, 2, 2, 3], [2, 2, 3, 4]),
    (['a', 'b', 'c'], ['b', 'c', 'd']),
    ([1, 2, 3], [4, 5, 6]),
    ([], [1, 2, 3]),
    ([1, 2, 3], []),
    ([1, 1, 2, 2], [1, 2, 2, 3])
]

for list1, list2 in test_cases:
    print(f"List1: {list1}")
    print(f"List2: {list2}")
    
    result1 = common_elements_set(list1, list2)
    result2 = common_elements_intersection(list1, list2)
    result3 = common_elements_loop(list1, list2)
    result4 = common_elements_comprehension(list1, list2)
    result5 = common_elements_comprehension_unique(list1, list2)
    result6 = common_elements_ordered(list1, list2)
    result7 = common_elements_counter(list1, list2)
    result8 = common_elements_all(list1, list2)
    
    print(f"Set intersection: {result1}")
    print(f"Intersection method: {result2}")
    print(f"Loop (unique): {result3}")
    print(f"Comprehension: {result4}")
    print(f"Comprehension unique: {result5}")
    print(f"Ordered: {result6}")
    print(f"Counter: {result7}")
    print(f"All duplicates: {result8}")
    print()

# Performance comparison
import time

list1 = list(range(1000))
list2 = list(range(500, 1500))

print("=== Performance Test ===")

start = time.time()
result1 = common_elements_set(list1, list2)
time1 = time.time() - start

start = time.time()
result2 = common_elements_loop(list1, list2)
time2 = time.time() - start

start = time.time()
result3 = common_elements_comprehension(list1, list2)
time3 = time.time() - start

print(f"Set intersection: {time1:.6f} seconds, {len(result1)} common elements")
print(f"Loop method: {time2:.6f} seconds, {len(result2)} common elements")
print(f"Comprehension: {time3:.6f} seconds, {len(result3)} common elements")

"""
Explanation:
- Set intersection (&) is most efficient for finding unique common elements
- intersection() method is explicit and readable
- Loop method preserves order and handles duplicates manually
- List comprehension is concise but may include duplicates
- Counter approach handles duplicate counts properly
- Different methods have different behaviors with duplicates
- Set operations are O(n) average case, much faster than nested loops
- Choose method based on whether you need to preserve order/duplicates
"""

