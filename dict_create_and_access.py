"""
Question 43: Dictionary Creation and Access
Write a Python program to create a dictionary and access its elements.

Answer and Explanation:
Dictionaries store key-value pairs and allow fast lookup by key.
"""

# Solution 1: Creating and accessing dictionary
def create_student_dict():
    # Create dictionary using curly braces
    student = {
        "name": "Alice",
        "age": 20,
        "grade": "A",
        "subjects": ["Math", "Science", "English"]
    }
    return student

# Solution 2: Accessing dictionary elements
def access_dict_elements(student_dict):
    # Access by key
    name = student_dict["name"]
    age = student_dict.get("age", "Not specified")
    
    # Safe access with default value
    phone = student_dict.get("phone", "No phone number")
    
    # Check if key exists
    has_grade = "grade" in student_dict
    
    return name, age, phone, has_grade

# Solution 3: Dictionary methods
def demonstrate_dict_methods(student_dict):
    # Get all keys
    keys = list(student_dict.keys())
    
    # Get all values
    values = list(student_dict.values())
    
    # Get all key-value pairs
    items = list(student_dict.items())
    
    # Update dictionary
    student_dict.update({"city": "New York", "country": "USA"})
    
    # Remove element
    removed_grade = student_dict.pop("grade", "No grade found")
    
    return keys, values, items, student_dict, removed_grade

# Test the functions
student = create_student_dict()
print("Student dictionary:", student)

name, age, phone, has_grade = access_dict_elements(student)
print(f"Name: {name}, Age: {age}, Phone: {phone}, Has Grade: {has_grade}")

keys, values, items, updated_student, removed = demonstrate_dict_methods(student.copy())
print(f"Keys: {keys}")
print(f"Values: {values}")
print(f"Items: {items}")
print(f"Updated student: {updated_student}")
print(f"Removed grade: {removed}")

"""
Explanation:
- Dictionaries use curly braces {} and key:value pairs
- Access elements using square brackets [] or .get() method
- .get() method returns default value if key doesn't exist
- 'in' operator checks if key exists in dictionary
- .keys(), .values(), .items() return view objects
- .update() adds multiple key-value pairs
- .pop() removes and returns value for given key
- Dictionaries are mutable and unordered (Python 3.7+ maintains insertion order)
"""
