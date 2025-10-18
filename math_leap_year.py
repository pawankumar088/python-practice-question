"""
Question 27: Check Leap Year
Write a Python program to check if a year is a leap year.

Answer and Explanation:
A leap year is divisible by 4, except for years divisible by 100, unless they're also divisible by 400.
"""

# Solution 1: Using nested if statements
def is_leap_year_nested(year):
    if year % 4 == 0:
        if year % 100 == 0:
            if year % 400 == 0:
                return True
            else:
                return False
        else:
            return True
    else:
        return False

# Solution 2: Using logical operators
def is_leap_year_logical(year):
    return (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0)

# Solution 3: Using calendar module
import calendar

def is_leap_year_calendar(year):
    return calendar.isleap(year)

# Solution 4: Using datetime module
from datetime import datetime

def is_leap_year_datetime(year):
    try:
        # Try to create February 29th
        datetime(year, 2, 29)
        return True
    except ValueError:
        return False

# Solution 5: One-liner with ternary operator
def is_leap_year_ternary(year):
    return True if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0) else False

# Test all solutions
test_years = [2000, 2004, 1900, 2001, 2020, 2100, 1600, 1700, 1800, 2024]

print("Year | Nested | Logical | Calendar | DateTime | Ternary")
print("-" * 55)

for year in test_years:
    result1 = is_leap_year_nested(year)
    result2 = is_leap_year_logical(year)
    result3 = is_leap_year_calendar(year)
    result4 = is_leap_year_datetime(year)
    result5 = is_leap_year_ternary(year)
    
    print(f"{year:4d} | {str(result1):6s} | {str(result2):7s} | {str(result3):8s} | {str(result4):8s} | {str(result5):7s}")

# Additional test with explanation
print("\nLeap Year Rules:")
print("1. Divisible by 4: Yes")
print("2. Divisible by 100: No (unless also divisible by 400)")
print("3. Divisible by 400: Yes")

"""
Explanation:
- Leap year rules: divisible by 4, not divisible by 100 unless divisible by 400
- Nested if statements make the logic explicit
- Logical operators combine conditions with and/or
- calendar.isleap() is the standard library function
- datetime approach tries to create Feb 29th (raises ValueError if invalid)
- Ternary operator provides concise conditional expression
- All methods handle edge cases like century years
- calendar.isleap() is most reliable and efficient
"""

