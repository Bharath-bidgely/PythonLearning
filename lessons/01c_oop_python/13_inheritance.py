"""
Lesson 13: Inheritance & Polymorphism
======================================
Learn how to create class hierarchies and write flexible, reusable code.
"""

# ============================================================================
# 1. BASIC INHERITANCE
# ============================================================================

class Animal:
    """Base class (Parent/Superclass)"""
    
    def __init__(self, name, species):
        self.name = name
        self.species = species
    
    def make_sound(self):
        return "Some generic sound"
    
    def info(self):
        return f"{self.name} is a {self.species}"


class Dog(Animal):
    """Derived class (Child/Subclass)"""
    
    def __init__(self, name, breed):
        # Call parent constructor
        super().__init__(name, "Dog")
        self.breed = breed
    
    # Override parent method
    def make_sound(self):
        return "Woof! Woof!"
    
    # Add new method
    def fetch(self):
        return f"{self.name} is fetching the ball!"


class Cat(Animal):
    """Another derived class"""
    
    def __init__(self, name, color):
        super().__init__(name, "Cat")
        self.color = color
    
    def make_sound(self):
        return "Meow!"
    
    def scratch(self):
        return f"{self.name} is scratching the furniture!"


# Create instances
dog = Dog("Buddy", "Golden Retriever")
cat = Cat("Whiskers", "Orange")

print(dog.info())           # Inherited from Animal
print(dog.make_sound())     # Overridden in Dog
print(dog.fetch())          # Specific to Dog

print(cat.info())           # Inherited from Animal
print(cat.make_sound())     # Overridden in Cat
print(cat.scratch())        # Specific to Cat


# ============================================================================
# 2. THE super() FUNCTION
# ============================================================================

class Employee:
    def __init__(self, name, employee_id):
        self.name = name
        self.employee_id = employee_id
    
    def get_details(self):
        return f"Employee: {self.name} (ID: {self.employee_id})"


class Manager(Employee):
    def __init__(self, name, employee_id, department):
        # Call parent constructor
        super().__init__(name, employee_id)
        self.department = department
        self.team = []
    
    def get_details(self):
        # Call parent method and extend it
        base_details = super().get_details()
        return f"{base_details}, Department: {self.department}"
    
    def add_team_member(self, employee):
        self.team.append(employee)


manager = Manager("Alice", "M001", "Engineering")
print(manager.get_details())


# ============================================================================
# 3. POLYMORPHISM - SAME INTERFACE, DIFFERENT BEHAVIOR
# ============================================================================

class Shape:
    """Base class for all shapes"""
    
    def area(self):
        raise NotImplementedError("Subclass must implement area()")
    
    def perimeter(self):
        raise NotImplementedError("Subclass must implement perimeter()")


class Rectangle(Shape):
    def __init__(self, width, height):
        self.width = width
        self.height = height
    
    def area(self):
        return self.width * self.height
    
    def perimeter(self):
        return 2 * (self.width + self.height)


class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius
    
    def area(self):
        import math
        return math.pi * self.radius ** 2
    
    def perimeter(self):
        import math
        return 2 * math.pi * self.radius


# Polymorphism in action - same method, different behavior
shapes = [
    Rectangle(5, 3),
    Circle(4),
    Rectangle(10, 2)
]

print("\nShape calculations:")
for shape in shapes:
    print(f"{shape.__class__.__name__}: Area = {shape.area():.2f}, Perimeter = {shape.perimeter():.2f}")


# ============================================================================
# 4. METHOD OVERRIDING
# ============================================================================

class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance
    
    def deposit(self, amount):
        self.balance += amount
        return f"Deposited ${amount}. New balance: ${self.balance}"
    
    def withdraw(self, amount):
        if amount > self.balance:
            return "Insufficient funds!"
        self.balance -= amount
        return f"Withdrew ${amount}. New balance: ${self.balance}"


class SavingsAccount(BankAccount):
    def __init__(self, owner, balance=0, interest_rate=0.02):
        super().__init__(owner, balance)
        self.interest_rate = interest_rate
    
    def add_interest(self):
        interest = self.balance * self.interest_rate
        self.balance += interest
        return f"Interest added: ${interest:.2f}. New balance: ${self.balance:.2f}"


class CheckingAccount(BankAccount):
    def __init__(self, owner, balance=0, overdraft_limit=100):
        super().__init__(owner, balance)
        self.overdraft_limit = overdraft_limit

    # Override withdraw to allow overdraft
    def withdraw(self, amount):
        if amount > self.balance + self.overdraft_limit:
            return "Exceeds overdraft limit!"
        self.balance -= amount
        return f"Withdrew ${amount}. New balance: ${self.balance}"


savings = SavingsAccount("Bharath", 1000, 0.05)
print(savings.add_interest())

checking = CheckingAccount("Alice", 100, 200)
print(checking.withdraw(250))  # Uses overdraft


# ============================================================================
# 5. MULTIPLE INHERITANCE
# ============================================================================

class Flyable:
    def fly(self):
        return f"{self.name} is flying!"


class Swimmable:
    def swim(self):
        return f"{self.name} is swimming!"


class Duck(Animal, Flyable, Swimmable):
    """Duck can fly and swim"""

    def __init__(self, name):
        Animal.__init__(self, name, "Duck")

    def make_sound(self):
        return "Quack!"


duck = Duck("Donald")
print(duck.make_sound())  # From Animal (overridden)
print(duck.fly())         # From Flyable
print(duck.swim())        # From Swimmable


# ============================================================================
# 6. ABSTRACT BASE CLASSES (ABC)
# ============================================================================

from abc import ABC, abstractmethod

class Vehicle(ABC):
    """Abstract base class - cannot be instantiated"""

    def __init__(self, brand, model):
        self.brand = brand
        self.model = model

    @abstractmethod
    def start_engine(self):
        """Must be implemented by subclasses"""
        pass

    @abstractmethod
    def stop_engine(self):
        """Must be implemented by subclasses"""
        pass

    def info(self):
        return f"{self.brand} {self.model}"


class Car(Vehicle):
    def start_engine(self):
        return f"{self.brand} {self.model}: Engine started with key"

    def stop_engine(self):
        return f"{self.brand} {self.model}: Engine stopped"


class ElectricCar(Vehicle):
    def start_engine(self):
        return f"{self.brand} {self.model}: Electric motor activated"

    def stop_engine(self):
        return f"{self.brand} {self.model}: Electric motor deactivated"


# vehicle = Vehicle("Generic", "Model")  # ❌ Error! Cannot instantiate abstract class
car = Car("Toyota", "Camry")
electric = ElectricCar("Tesla", "Model 3")

print(car.start_engine())
print(electric.start_engine())


# ============================================================================
# 7. isinstance() AND issubclass()
# ============================================================================

print("\nType checking:")
print(f"Is dog an Animal? {isinstance(dog, Animal)}")        # True
print(f"Is dog a Dog? {isinstance(dog, Dog)}")               # True
print(f"Is dog a Cat? {isinstance(dog, Cat)}")               # False

print(f"Is Dog subclass of Animal? {issubclass(Dog, Animal)}")  # True
print(f"Is Cat subclass of Animal? {issubclass(Cat, Animal)}")  # True
print(f"Is Dog subclass of Cat? {issubclass(Dog, Cat)}")        # False


# ============================================================================
# 8. METHOD RESOLUTION ORDER (MRO)
# ============================================================================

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

d = D()
print(f"\nMethod result: {d.method()}")  # Which method is called?
print(f"MRO: {[cls.__name__ for cls in D.__mro__]}")  # D -> B -> C -> A -> object


# ============================================================================
# EXERCISES
# ============================================================================

print("\n" + "="*50)
print("EXERCISES")
print("="*50)

# Exercise 1: Create a simple inheritance hierarchy
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def introduce(self):
        return f"Hi, I'm {self.name}, {self.age} years old"


class Student(Person):
    def __init__(self, name, age, student_id):
        super().__init__(name, age)
        self.student_id = student_id
        self.grades = []

    def introduce(self):
        return f"{super().introduce()}, Student ID: {self.student_id}"


student = Student("Bharath", 25, "S001")
print(f"✅ Exercise 1: {student.introduce()}")


# Exercise 2: Polymorphism with payment methods
class PaymentMethod(ABC):
    @abstractmethod
    def process_payment(self, amount):
        pass


class CreditCard(PaymentMethod):
    def __init__(self, card_number):
        self.card_number = card_number

    def process_payment(self, amount):
        return f"Charged ${amount} to credit card ending in {self.card_number[-4:]}"


class PayPal(PaymentMethod):
    def __init__(self, email):
        self.email = email

    def process_payment(self, amount):
        return f"Paid ${amount} via PayPal ({self.email})"


payments = [
    CreditCard("1234567890123456"),
    PayPal("bharath@example.com")
]

print("✅ Exercise 2: Payment processing")
for payment in payments:
    print(f"  {payment.process_payment(100)}")


# Exercise 3: Multiple inheritance
class Teacher(Person):
    def __init__(self, name, age, subject):
        super().__init__(name, age)
        self.subject = subject

    def teach(self):
        return f"{self.name} teaches {self.subject}"


class TeachingAssistant(Student, Teacher):
    def __init__(self, name, age, student_id, subject):
        Student.__init__(self, name, age, student_id)
        Teacher.__init__(self, name, age, subject)

    def introduce(self):
        return f"{self.name}: TA for {self.subject}, Student ID: {self.student_id}"


ta = TeachingAssistant("Alice", 23, "S002", "Python Programming")
print(f"✅ Exercise 3: {ta.introduce()}")


print("\n✅ Lesson 13 Complete! You understand inheritance and polymorphism!")
print("Next: Lesson 14 - SOLID Principles")

