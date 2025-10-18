"""
Question 51: Class Inheritance
Write a Python program to demonstrate class inheritance.

Answer and Explanation:
Inheritance allows classes to inherit attributes and methods from parent classes.
"""

# Solution 1: Basic inheritance
class Animal:
    def __init__(self, name, species):
        self.name = name
        self.species = species
    
    def make_sound(self):
        return "Some generic animal sound"
    
    def move(self):
        return f"{self.name} moves around"
    
    def __str__(self):
        return f"{self.name} the {self.species}"

class Dog(Animal):
    def __init__(self, name, breed):
        super().__init__(name, "Dog")  # Call parent constructor
        self.breed = breed
    
    def make_sound(self):  # Override parent method
        return "Woof! Woof!"
    
    def fetch(self):  # New method specific to Dog
        return f"{self.name} fetches the ball"

class Cat(Animal):
    def __init__(self, name, color):
        super().__init__(name, "Cat")
        self.color = color
    
    def make_sound(self):  # Override parent method
        return "Meow! Meow!"
    
    def climb(self):  # New method specific to Cat
        return f"{self.name} climbs the tree"

# Solution 2: Multiple inheritance
class Flyable:
    def fly(self):
        return "Flying through the air"

class Swimmable:
    def swim(self):
        return "Swimming in water"

class Duck(Animal, Flyable, Swimmable):
    def __init__(self, name):
        super().__init__(name, "Duck")
    
    def make_sound(self):
        return "Quack! Quack!"

# Solution 3: Abstract base class
from abc import ABC, abstractmethod

class Shape(ABC):
    def __init__(self, name):
        self.name = name
    
    @abstractmethod
    def area(self):
        pass
    
    @abstractmethod
    def perimeter(self):
        pass
    
    def describe(self):
        return f"This is a {self.name}"

class Rectangle(Shape):
    def __init__(self, width, height):
        super().__init__("Rectangle")
        self.width = width
        self.height = height
    
    def area(self):
        return self.width * self.height
    
    def perimeter(self):
        return 2 * (self.width + self.height)

class Circle(Shape):
    def __init__(self, radius):
        super().__init__("Circle")
        self.radius = radius
    
    def area(self):
        import math
        return math.pi * self.radius ** 2
    
    def perimeter(self):
        import math
        return 2 * math.pi * self.radius

# Solution 4: Method resolution order (MRO)
class A:
    def method(self):
        return "A"

class B(A):
    def method(self):
        return "B"

class C(A):
    def method(self):
        return "C"

class D(B, C):
    pass

# Test the classes
print("=== Testing Basic Inheritance ===")
dog = Dog("Buddy", "Golden Retriever")
cat = Cat("Whiskers", "Orange")

print(dog)
print(f"Dog sound: {dog.make_sound()}")
print(f"Dog move: {dog.move()}")
print(f"Dog fetch: {dog.fetch()}")

print(f"\n{cat}")
print(f"Cat sound: {cat.make_sound()}")
print(f"Cat move: {cat.move()}")
print(f"Cat climb: {cat.climb()}")

print("\n=== Testing Multiple Inheritance ===")
duck = Duck("Donald")
print(duck)
print(f"Duck sound: {duck.make_sound()}")
print(f"Duck move: {duck.move()}")
print(f"Duck fly: {duck.fly()}")
print(f"Duck swim: {duck.swim()}")

print("\n=== Testing Abstract Base Class ===")
rectangle = Rectangle(5, 3)
circle = Circle(4)

print(rectangle.describe())
print(f"Rectangle area: {rectangle.area()}")
print(f"Rectangle perimeter: {rectangle.perimeter()}")

print(f"\n{circle.describe()}")
print(f"Circle area: {circle.area():.2f}")
print(f"Circle perimeter: {circle.perimeter():.2f}")

print("\n=== Testing Method Resolution Order ===")
d = D()
print(f"D.method() returns: {d.method()}")
print(f"MRO for D: {D.__mro__}")

# Test isinstance and issubclass
print(f"\n=== Type Checking ===")
print(f"dog is instance of Animal: {isinstance(dog, Animal)}")
print(f"dog is instance of Dog: {isinstance(dog, Dog)}")
print(f"Dog is subclass of Animal: {issubclass(Dog, Animal)}")
print(f"Dog is subclass of Cat: {issubclass(Dog, Cat)}")

# Polymorphism example
animals = [dog, cat, duck]
print(f"\n=== Polymorphism ===")
for animal in animals:
    print(f"{animal.name} says: {animal.make_sound()}")

"""
Explanation:
- super() calls the parent class method
- Method overriding replaces parent method with child implementation
- Multiple inheritance allows inheriting from multiple parent classes
- ABC (Abstract Base Class) prevents instantiation of incomplete classes
- @abstractmethod decorator marks methods that must be implemented
- MRO (Method Resolution Order) determines which method to call
- isinstance() checks if object is instance of class
- issubclass() checks if class is subclass of another
- Polymorphism allows same interface for different types
- Inheritance promotes code reuse and organization
- Child classes can add new methods and attributes
- Parent class methods can be called using super()
"""
