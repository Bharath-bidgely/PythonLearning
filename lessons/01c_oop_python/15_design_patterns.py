"""
Lesson 15: Design Patterns
===========================
Learn common design patterns used in software development.

Categories:
1. Creational Patterns - Object creation
2. Structural Patterns - Object composition
3. Behavioral Patterns - Object interaction
"""

# ============================================================================
# 1. SINGLETON PATTERN (Creational)
# ============================================================================
# Ensure a class has only ONE instance

class DatabaseConnection:
    _instance = None
    
    def __new__(cls):
        if cls._instance is None:
            print("Creating new database connection...")
            cls._instance = super().__new__(cls)
            cls._instance.connection = "Connected to DB"
        return cls._instance
    
    def query(self, sql):
        return f"Executing: {sql}"


# Usage - always returns same instance
db1 = DatabaseConnection()
db2 = DatabaseConnection()
db3 = DatabaseConnection()

print(f"Same instance? {db1 is db2 is db3}")  # True
print(db1.query("SELECT * FROM users"))


# ============================================================================
# 2. FACTORY PATTERN (Creational)
# ============================================================================
# Create objects without specifying exact class

from abc import ABC, abstractmethod

class Animal(ABC):
    @abstractmethod
    def speak(self):
        pass


class Dog(Animal):
    def speak(self):
        return "Woof!"


class Cat(Animal):
    def speak(self):
        return "Meow!"


class Bird(Animal):
    def speak(self):
        return "Tweet!"


class AnimalFactory:
    """Factory to create animals"""
    
    @staticmethod
    def create_animal(animal_type):
        if animal_type == "dog":
            return Dog()
        elif animal_type == "cat":
            return Cat()
        elif animal_type == "bird":
            return Bird()
        else:
            raise ValueError(f"Unknown animal type: {animal_type}")


# Usage - don't need to know exact class
factory = AnimalFactory()
animals = [
    factory.create_animal("dog"),
    factory.create_animal("cat"),
    factory.create_animal("bird")
]

for animal in animals:
    print(animal.speak())


# ============================================================================
# 3. BUILDER PATTERN (Creational)
# ============================================================================
# Construct complex objects step by step

class Pizza:
    def __init__(self):
        self.size = None
        self.cheese = False
        self.pepperoni = False
        self.mushrooms = False
        self.olives = False
    
    def __str__(self):
        toppings = []
        if self.cheese: toppings.append("cheese")
        if self.pepperoni: toppings.append("pepperoni")
        if self.mushrooms: toppings.append("mushrooms")
        if self.olives: toppings.append("olives")
        
        return f"{self.size} pizza with {', '.join(toppings)}"


class PizzaBuilder:
    def __init__(self):
        self.pizza = Pizza()
    
    def set_size(self, size):
        self.pizza.size = size
        return self  # Return self for chaining
    
    def add_cheese(self):
        self.pizza.cheese = True
        return self
    
    def add_pepperoni(self):
        self.pizza.pepperoni = True
        return self
    
    def add_mushrooms(self):
        self.pizza.mushrooms = True
        return self
    
    def add_olives(self):
        self.pizza.olives = True
        return self
    
    def build(self):
        return self.pizza


# Usage - fluent interface (method chaining)
pizza = (PizzaBuilder()
         .set_size("Large")
         .add_cheese()
         .add_pepperoni()
         .add_mushrooms()
         .build())

print(pizza)


# ============================================================================
# 4. OBSERVER PATTERN (Behavioral)
# ============================================================================
# Define one-to-many dependency (publish-subscribe)

class Subject:
    """Observable object"""
    
    def __init__(self):
        self._observers = []
        self._state = None
    
    def attach(self, observer):
        self._observers.append(observer)
    
    def detach(self, observer):
        self._observers.remove(observer)
    
    def notify(self):
        for observer in self._observers:
            observer.update(self._state)
    
    def set_state(self, state):
        self._state = state
        self.notify()


class Observer(ABC):
    @abstractmethod
    def update(self, state):
        pass


class EmailObserver(Observer):
    def update(self, state):
        print(f"Email notification: State changed to {state}")


class SMSObserver(Observer):
    def update(self, state):
        print(f"SMS notification: State changed to {state}")


class LogObserver(Observer):
    def update(self, state):
        print(f"Log: State changed to {state}")


# Usage
subject = Subject()
subject.attach(EmailObserver())
subject.attach(SMSObserver())
subject.attach(LogObserver())

print("\nChanging state to 'Active':")
subject.set_state("Active")

print("\nChanging state to 'Inactive':")
subject.set_state("Inactive")


# ============================================================================
# 5. STRATEGY PATTERN (Behavioral)
# ============================================================================
# Define family of algorithms, make them interchangeable

class PaymentStrategy(ABC):
    @abstractmethod
    def pay(self, amount):
        pass


class CreditCardStrategy(PaymentStrategy):
    def __init__(self, card_number):
        self.card_number = card_number

    def pay(self, amount):
        return f"Paid ${amount} with credit card {self.card_number[-4:]}"


class PayPalStrategy(PaymentStrategy):
    def __init__(self, email):
        self.email = email

    def pay(self, amount):
        return f"Paid ${amount} via PayPal ({self.email})"


class CryptoStrategy(PaymentStrategy):
    def __init__(self, wallet_address):
        self.wallet_address = wallet_address

    def pay(self, amount):
        return f"Paid ${amount} via crypto to {self.wallet_address[:10]}..."


class ShoppingCart:
    def __init__(self):
        self.items = []
        self.payment_strategy = None

    def add_item(self, item, price):
        self.items.append({"item": item, "price": price})

    def set_payment_strategy(self, strategy: PaymentStrategy):
        self.payment_strategy = strategy

    def checkout(self):
        total = sum(item["price"] for item in self.items)
        if self.payment_strategy:
            return self.payment_strategy.pay(total)
        return "No payment method selected"


# Usage - easily switch payment methods
cart = ShoppingCart()
cart.add_item("Laptop", 1000)
cart.add_item("Mouse", 25)

cart.set_payment_strategy(CreditCardStrategy("1234567890123456"))
print(cart.checkout())

cart.set_payment_strategy(PayPalStrategy("user@example.com"))
print(cart.checkout())


# ============================================================================
# 6. DECORATOR PATTERN (Structural)
# ============================================================================
# Add behavior to objects dynamically

class Coffee(ABC):
    @abstractmethod
    def cost(self):
        pass

    @abstractmethod
    def description(self):
        pass


class SimpleCoffee(Coffee):
    def cost(self):
        return 5

    def description(self):
        return "Simple coffee"


class CoffeeDecorator(Coffee):
    def __init__(self, coffee: Coffee):
        self._coffee = coffee

    def cost(self):
        return self._coffee.cost()

    def description(self):
        return self._coffee.description()


class MilkDecorator(CoffeeDecorator):
    def cost(self):
        return self._coffee.cost() + 1

    def description(self):
        return self._coffee.description() + ", milk"


class SugarDecorator(CoffeeDecorator):
    def cost(self):
        return self._coffee.cost() + 0.5

    def description(self):
        return self._coffee.description() + ", sugar"


class WhippedCreamDecorator(CoffeeDecorator):
    def cost(self):
        return self._coffee.cost() + 2

    def description(self):
        return self._coffee.description() + ", whipped cream"


# Usage - wrap decorators
coffee = SimpleCoffee()
print(f"{coffee.description()}: ${coffee.cost()}")

coffee_with_milk = MilkDecorator(coffee)
print(f"{coffee_with_milk.description()}: ${coffee_with_milk.cost()}")

fancy_coffee = WhippedCreamDecorator(SugarDecorator(MilkDecorator(SimpleCoffee())))
print(f"{fancy_coffee.description()}: ${fancy_coffee.cost()}")


# ============================================================================
# 7. ADAPTER PATTERN (Structural)
# ============================================================================
# Make incompatible interfaces work together

class EuropeanSocket:
    def voltage(self):
        return 230

    def plug_type(self):
        return "Type C"


class USASocket:
    def voltage(self):
        return 110

    def plug_type(self):
        return "Type A"


class SocketAdapter:
    """Adapter to make European socket work like USA socket"""

    def __init__(self, european_socket: EuropeanSocket):
        self.socket = european_socket

    def voltage(self):
        # Convert voltage
        return 110

    def plug_type(self):
        return "Type A (adapted from Type C)"


# Usage
eu_socket = EuropeanSocket()
print(f"European: {eu_socket.voltage()}V, {eu_socket.plug_type()}")

adapter = SocketAdapter(eu_socket)
print(f"Adapted: {adapter.voltage()}V, {adapter.plug_type()}")


# ============================================================================
# 8. FACADE PATTERN (Structural)
# ============================================================================
# Provide simplified interface to complex subsystem

class CPU:
    def freeze(self):
        return "CPU frozen"

    def execute(self):
        return "CPU executing"


class Memory:
    def load(self):
        return "Memory loaded"


class HardDrive:
    def read(self):
        return "Hard drive reading"


class ComputerFacade:
    """Simplified interface to start computer"""

    def __init__(self):
        self.cpu = CPU()
        self.memory = Memory()
        self.hard_drive = HardDrive()

    def start(self):
        """Simple method hides complex startup process"""
        results = []
        results.append(self.cpu.freeze())
        results.append(self.memory.load())
        results.append(self.hard_drive.read())
        results.append(self.cpu.execute())
        return " -> ".join(results)


# Usage - simple interface
computer = ComputerFacade()
print(f"Starting computer: {computer.start()}")


# ============================================================================
# REAL-WORLD EXAMPLE: Notification System
# ============================================================================

print("\n" + "="*50)
print("REAL-WORLD EXAMPLE: Notification System")
print("="*50)

# Combining multiple patterns

# 1. Singleton for configuration
class NotificationConfig:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance.settings = {"enabled": True, "max_retries": 3}
        return cls._instance


# 2. Factory for creating notifiers
class NotifierFactory:
    @staticmethod
    def create(notifier_type):
        if notifier_type == "email":
            return EmailNotifier()
        elif notifier_type == "sms":
            return SMSNotifier()
        elif notifier_type == "push":
            return PushNotifier()


class EmailNotifier:
    def send(self, message):
        return f"Email: {message}"


class SMSNotifier:
    def send(self, message):
        return f"SMS: {message}"


class PushNotifier:
    def send(self, message):
        return f"Push: {message}"


# 3. Strategy for notification delivery
class NotificationService:
    def __init__(self):
        self.config = NotificationConfig()
        self.notifiers = []

    def add_notifier(self, notifier_type):
        notifier = NotifierFactory.create(notifier_type)
        self.notifiers.append(notifier)

    def send_notification(self, message):
        if not self.config.settings["enabled"]:
            return "Notifications disabled"

        results = []
        for notifier in self.notifiers:
            results.append(notifier.send(message))
        return results


# Usage
service = NotificationService()
service.add_notifier("email")
service.add_notifier("sms")
service.add_notifier("push")

results = service.send_notification("Your order has shipped!")
for result in results:
    print(result)


# ============================================================================
# EXERCISES
# ============================================================================

print("\n" + "="*50)
print("EXERCISES")
print("="*50)

# Exercise 1: Implement Singleton for Logger
class Logger:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance.logs = []
        return cls._instance

    def log(self, message):
        self.logs.append(message)
        print(f"[LOG] {message}")


logger1 = Logger()
logger2 = Logger()
logger1.log("First message")
logger2.log("Second message")
print(f"✅ Exercise 1: Same instance? {logger1 is logger2}")
print(f"  Total logs: {len(logger1.logs)}")


# Exercise 2: Implement Factory for Shapes
class ShapeFactory:
    @staticmethod
    def create(shape_type, *args):
        if shape_type == "circle":
            return Circle(args[0])
        elif shape_type == "rectangle":
            return Rectangle(args[0], args[1])


class Circle:
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        import math
        return math.pi * self.radius ** 2


class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height


shapes = [
    ShapeFactory.create("circle", 5),
    ShapeFactory.create("rectangle", 4, 6)
]

print("✅ Exercise 2: Shape areas:")
for shape in shapes:
    print(f"  {shape.__class__.__name__}: {shape.area():.2f}")


print("\n✅ Lesson 15 Complete! You understand design patterns!")
print("\n🎉 OOP PYTHON COMPLETE!")
print("Next: Advanced Python (Decorators, Generators, Multithreading, Async)")

