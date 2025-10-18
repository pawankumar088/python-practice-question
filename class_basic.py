"""
Question 50: Basic Class Definition
Write a Python program to create a basic class with attributes and methods.

Answer and Explanation:
Classes are blueprints for creating objects with attributes and methods.
"""

# Solution 1: Basic class with attributes and methods
class Person:
    # Class variable (shared by all instances)
    species = "Homo sapiens"
    
    def __init__(self, name, age):
        # Instance variables (unique to each instance)
        self.name = name
        self.age = age
    
    def introduce(self):
        return f"Hi, I'm {self.name} and I'm {self.age} years old."
    
    def have_birthday(self):
        self.age += 1
        return f"Happy birthday! {self.name} is now {self.age} years old."
    
    def is_adult(self):
        return self.age >= 18

# Solution 2: Class with properties
class Circle:
    def __init__(self, radius):
        self._radius = radius  # Private attribute (convention)
    
    @property
    def radius(self):
        return self._radius
    
    @radius.setter
    def radius(self, value):
        if value < 0:
            raise ValueError("Radius cannot be negative")
        self._radius = value
    
    @property
    def area(self):
        import math
        return math.pi * self._radius ** 2
    
    @property
    def circumference(self):
        import math
        return 2 * math.pi * self._radius

# Solution 3: Class with class methods and static methods
class MathUtils:
    pi = 3.14159
    
    def __init__(self, name):
        self.name = name
    
    def instance_method(self):
        return f"This is an instance method of {self.name}"
    
    @classmethod
    def class_method(cls):
        return f"This is a class method. Pi = {cls.pi}"
    
    @staticmethod
    def static_method(x, y):
        return x + y

# Solution 4: Class with string representation methods
class Book:
    def __init__(self, title, author, pages):
        self.title = title
        self.author = author
        self.pages = pages
    
    def __str__(self):
        return f"'{self.title}' by {self.author}"
    
    def __repr__(self):
        return f"Book('{self.title}', '{self.author}', {self.pages})"
    
    def __len__(self):
        return self.pages

# Test the classes
print("=== Testing Person class ===")
person1 = Person("Alice", 25)
person2 = Person("Bob", 17)

print(person1.introduce())
print(person2.introduce())
print(f"Alice is adult: {person1.is_adult()}")
print(f"Bob is adult: {person2.is_adult()}")
print(person1.have_birthday())
print(f"Species: {Person.species}")

print("\n=== Testing Circle class ===")
circle = Circle(5)
print(f"Radius: {circle.radius}")
print(f"Area: {circle.area:.2f}")
print(f"Circumference: {circle.circumference:.2f}")

# Test property setter
circle.radius = 10
print(f"New radius: {circle.radius}")
print(f"New area: {circle.area:.2f}")

print("\n=== Testing MathUtils class ===")
math_utils = MathUtils("Calculator")
print(math_utils.instance_method())
print(MathUtils.class_method())
print(f"Static method result: {MathUtils.static_method(5, 3)}")

print("\n=== Testing Book class ===")
book = Book("Python Programming", "Guido van Rossum", 300)
print(f"String representation: {book}")
print(f"Repr representation: {repr(book)}")
print(f"Length (pages): {len(book)}")

# Test list of objects
books = [
    Book("1984", "George Orwell", 328),
    Book("To Kill a Mockingbird", "Harper Lee", 281),
    Book("Pride and Prejudice", "Jane Austen", 432)
]

print("\nList of books:")
for book in books:
    print(f"- {book} ({len(book)} pages)")

"""
Explanation:
- __init__ is the constructor method called when creating objects
- self refers to the instance being created
- Class variables are shared by all instances
- Instance variables are unique to each instance
- @property decorator creates getter methods
- @property.setter decorator creates setter methods
- @classmethod decorator creates methods that work with the class
- @staticmethod decorator creates methods that don't need self or cls
- __str__ provides string representation for print()
- __repr__ provides string representation for debugging
- __len__ allows len() function to work with objects
- Private attributes use underscore prefix (convention)
- Methods can access both class and instance variables
"""
