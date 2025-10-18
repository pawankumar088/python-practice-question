"""
Question 26: Print Multiplication Table
Write a Python program to print the multiplication table of a given number.

Answer and Explanation:
We use a for loop to iterate through numbers 1 to 10 and multiply with the given number.
"""

# Solution 1: Basic multiplication table
def multiplication_table_basic(number):
    print(f"Multiplication table for {number}:")
    for i in range(1, 11):
        result = number * i
        print(f"{number} × {i} = {result}")

# Solution 2: Custom range multiplication table
def multiplication_table_custom(number, start, end):
    print(f"Multiplication table for {number} from {start} to {end}:")
    for i in range(start, end + 1):
        result = number * i
        print(f"{number} × {i} = {result}")

# Solution 3: Formatted multiplication table
def multiplication_table_formatted(number):
    print(f"Multiplication table for {number}:")
    print("-" * 20)
    for i in range(1, 11):
        result = number * i
        print(f"{number:2d} × {i:2d} = {result:3d}")

# Solution 4: Using while loop
def multiplication_table_while(number):
    print(f"Multiplication table for {number}:")
    i = 1
    while i <= 10:
        result = number * i
        print(f"{number} × {i} = {result}")
        i += 1

# Solution 5: Return as list
def multiplication_table_list(number, limit=10):
    table = []
    for i in range(1, limit + 1):
        table.append(f"{number} × {i} = {number * i}")
    return table

# Test all solutions
test_number = 5

print("=== Basic Table ===")
multiplication_table_basic(test_number)

print("\n=== Custom Range (1 to 5) ===")
multiplication_table_custom(test_number, 1, 5)

print("\n=== Formatted Table ===")
multiplication_table_formatted(test_number)

print("\n=== While Loop Table ===")
multiplication_table_while(test_number)

print("\n=== Table as List ===")
table_list = multiplication_table_list(test_number)
for row in table_list:
    print(row)

"""
Explanation:
- range(1, 11) generates numbers from 1 to 10
- f-strings provide formatted output with variables
- :2d and :3d format integers with specific width
- while loop continues until condition becomes False
- Lists can store formatted strings for later use
- All methods demonstrate different ways to iterate and format output
- Custom ranges allow flexibility in table size
"""

