"""
Lesson 12: Classes & Objects
=============================
Learn Object-Oriented Programming (OOP) fundamentals in Python.
"""

# ============================================================================
# 1. CREATING A SIMPLE CLASS
# ============================================================================

class Dog:
    """A simple Dog class"""
    
    # Class attribute (shared by all instances)
    species = "Canis familiaris"
    
    # Constructor (initializer)
    def __init__(self, name, age):
        # Instance attributes (unique to each instance)
        self.name = name
        self.age = age
    
    # Instance method
    def bark(self):
        return f"{self.name} says Woof!"
    
    def get_info(self):
        return f"{self.name} is {self.age} years old"


# Creating objects (instances)
dog1 = Dog("Buddy", 3)
dog2 = Dog("Max", 5)

print(dog1.bark())        # Buddy says Woof!
print(dog2.get_info())    # Max is 5 years old
print(dog1.species)       # Canis familiaris (class attribute)


# ============================================================================
# 2. THE __init__ METHOD (Constructor)
# ============================================================================

class Person:
    def __init__(self, name, age, city):
        """Initialize a Person object"""
        self.name = name
        self.age = age
        self.city = city
        print(f"Person object created: {name}")
    
    def introduce(self):
        return f"Hi, I'm {self.name}, {self.age} years old, from {self.city}"


person = Person("Bharath", 25, "Bangalore")
print(person.introduce())


# ============================================================================
# 3. INSTANCE vs CLASS ATTRIBUTES
# ============================================================================

class Employee:
    # Class attribute (shared by all employees)
    company = "Bidgely"
    employee_count = 0
    
    def __init__(self, name, salary):
        # Instance attributes (unique to each employee)
        self.name = name
        self.salary = salary
        Employee.employee_count += 1  # Increment class attribute


emp1 = Employee("Alice", 50000)
emp2 = Employee("Bob", 60000)

print(f"Company: {Employee.company}")
print(f"Total employees: {Employee.employee_count}")
print(f"Employee 1: {emp1.name}, Salary: ${emp1.salary}")


# ============================================================================
# 4. INSTANCE METHODS, CLASS METHODS, STATIC METHODS
# ============================================================================

class Calculator:
    """Demonstrate different types of methods"""
    
    def __init__(self, name):
        self.name = name
    
    # Instance method (has access to self)
    def add(self, a, b):
        return a + b
    
    # Class method (has access to cls, not self)
    @classmethod
    def multiply(cls, a, b):
        return a * b
    
    # Static method (no access to self or cls)
    @staticmethod
    def subtract(a, b):
        return a - b


calc = Calculator("MyCalc")
print(f"Instance method: {calc.add(5, 3)}")           # 8
print(f"Class method: {Calculator.multiply(5, 3)}")   # 15
print(f"Static method: {Calculator.subtract(5, 3)}") # 2


# ============================================================================
# 5. SPECIAL (MAGIC/DUNDER) METHODS
# ============================================================================

class Book:
    def __init__(self, title, author, pages):
        self.title = title
        self.author = author
        self.pages = pages
    
    # String representation (for print)
    def __str__(self):
        return f"'{self.title}' by {self.author}"
    
    # Official representation (for debugging)
    def __repr__(self):
        return f"Book('{self.title}', '{self.author}', {self.pages})"
    
    # Length
    def __len__(self):
        return self.pages
    
    # Comparison
    def __eq__(self, other):
        return self.pages == other.pages
    
    def __lt__(self, other):
        return self.pages < other.pages


book1 = Book("Python Basics", "John Doe", 300)
book2 = Book("Advanced Python", "Jane Smith", 450)

print(book1)                    # Uses __str__
print(repr(book2))              # Uses __repr__
print(f"Pages: {len(book1)}")   # Uses __len__
print(book1 == book2)           # Uses __eq__
print(book1 < book2)            # Uses __lt__


# ============================================================================
# 6. PROPERTIES (GETTERS AND SETTERS)
# ============================================================================

class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self._balance = balance  # Convention: _ means "private"
    
    # Getter
    @property
    def balance(self):
        return self._balance
    
    # Setter
    @balance.setter
    def balance(self, amount):
        if amount < 0:
            raise ValueError("Balance cannot be negative!")
        self._balance = amount
    
    def deposit(self, amount):
        if amount > 0:
            self._balance += amount
    
    def withdraw(self, amount):
        if amount > self._balance:
            raise ValueError("Insufficient funds!")
        self._balance -= amount


account = BankAccount("Bharath", 1000)
print(f"Balance: ${account.balance}")  # Uses getter
account.deposit(500)
print(f"After deposit: ${account.balance}")


# ============================================================================
# 7. ENCAPSULATION (PUBLIC, PROTECTED, PRIVATE)
# ============================================================================

class User:
    def __init__(self, username, password):
        self.username = username          # Public
        self._email = None                # Protected (convention: single _)
        self.__password = password        # Private (name mangling: double __)

    def get_password(self):
        """Controlled access to private attribute"""
        return "***hidden***"

    def verify_password(self, password):
        return self.__password == password


user = User("bharath", "secret123")
print(f"Username: {user.username}")           # OK - public
print(f"Email: {user._email}")                # OK but discouraged - protected
# print(user.__password)                      # ❌ Error - private
print(f"Password: {user.get_password()}")     # OK - controlled access
print(f"Verify: {user.verify_password('secret123')}")  # True


# ============================================================================
# 8. CLASS INHERITANCE PREVIEW
# ============================================================================

class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        return "Some sound"


class Cat(Animal):  # Cat inherits from Animal
    def speak(self):
        return f"{self.name} says Meow!"


cat = Cat("Whiskers")
print(cat.speak())  # Whiskers says Meow!


# ============================================================================
# EXERCISES
# ============================================================================

print("\n" + "="*50)
print("EXERCISES")
print("="*50)

# Exercise 1: Create a Rectangle class
class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

    def perimeter(self):
        return 2 * (self.width + self.height)

    def __str__(self):
        return f"Rectangle({self.width}x{self.height})"


rect = Rectangle(5, 3)
print(f"✅ Exercise 1: {rect}, Area: {rect.area()}, Perimeter: {rect.perimeter()}")


# Exercise 2: Create a Student class with grades
class Student:
    def __init__(self, name, student_id):
        self.name = name
        self.student_id = student_id
        self.grades = []

    def add_grade(self, grade):
        self.grades.append(grade)

    def get_average(self):
        if not self.grades:
            return 0
        return sum(self.grades) / len(self.grades)

    def __str__(self):
        return f"Student: {self.name} (ID: {self.student_id})"


student = Student("Bharath", "S001")
student.add_grade(85)
student.add_grade(90)
student.add_grade(78)
print(f"✅ Exercise 2: {student}, Average: {student.get_average():.2f}")


# Exercise 3: Create a Counter class
class Counter:
    def __init__(self, start=0):
        self.count = start

    def increment(self):
        self.count += 1

    def decrement(self):
        self.count -= 1

    def reset(self):
        self.count = 0

    def __str__(self):
        return f"Count: {self.count}"


counter = Counter(10)
counter.increment()
counter.increment()
counter.decrement()
print(f"✅ Exercise 3: {counter}")


# Exercise 4: Create a Temperature class with property
class Temperature:
    def __init__(self, celsius=0):
        self._celsius = celsius

    @property
    def celsius(self):
        return self._celsius

    @celsius.setter
    def celsius(self, value):
        if value < -273.15:
            raise ValueError("Temperature below absolute zero!")
        self._celsius = value

    @property
    def fahrenheit(self):
        return (self._celsius * 9/5) + 32

    @fahrenheit.setter
    def fahrenheit(self, value):
        self.celsius = (value - 32) * 5/9


temp = Temperature(25)
print(f"✅ Exercise 4: {temp.celsius}°C = {temp.fahrenheit}°F")
temp.fahrenheit = 100
print(f"  After setting to 100°F: {temp.celsius:.2f}°C")


# Exercise 5: Create a Product class with comparison
class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price

    def __str__(self):
        return f"{self.name}: ${self.price}"

    def __eq__(self, other):
        return self.price == other.price

    def __lt__(self, other):
        return self.price < other.price


p1 = Product("Laptop", 1000)
p2 = Product("Phone", 500)
p3 = Product("Tablet", 500)

print(f"✅ Exercise 5:")
print(f"  {p1}")
print(f"  {p2}")
print(f"  Phone == Tablet? {p2 == p3}")
print(f"  Phone < Laptop? {p2 < p1}")


print("\n✅ Lesson 12 Complete! You understand classes and objects!")
print("Next: Lesson 13 - Inheritance & Polymorphism")

