"""
Lesson 14: SOLID Principles
============================
Learn the 5 fundamental principles of object-oriented design.

SOLID stands for:
S - Single Responsibility Principle
O - Open/Closed Principle
L - Liskov Substitution Principle
I - Interface Segregation Principle
D - Dependency Inversion Principle
"""

# ============================================================================
# 1. SINGLE RESPONSIBILITY PRINCIPLE (SRP)
# ============================================================================
# A class should have only ONE reason to change (one responsibility)

# ❌ BAD: Multiple responsibilities
class UserBad:
    def __init__(self, name, email):
        self.name = name
        self.email = email
    
    def save_to_database(self):
        # Database logic - responsibility 1
        print(f"Saving {self.name} to database...")
    
    def send_email(self):
        # Email logic - responsibility 2
        print(f"Sending email to {self.email}...")
    
    def generate_report(self):
        # Report logic - responsibility 3
        print(f"Generating report for {self.name}...")


# ✅ GOOD: Single responsibility per class
class User:
    def __init__(self, name, email):
        self.name = name
        self.email = email


class UserRepository:
    """Handles database operations"""
    def save(self, user):
        print(f"Saving {user.name} to database...")


class EmailService:
    """Handles email operations"""
    def send(self, user, message):
        print(f"Sending email to {user.email}: {message}")


class ReportGenerator:
    """Handles report generation"""
    def generate(self, user):
        print(f"Generating report for {user.name}...")


# Usage
user = User("Bharath", "bharath@bidgely.com")
repo = UserRepository()
email_service = EmailService()
report_gen = ReportGenerator()

repo.save(user)
email_service.send(user, "Welcome!")
report_gen.generate(user)


# ============================================================================
# 2. OPEN/CLOSED PRINCIPLE (OCP)
# ============================================================================
# Classes should be OPEN for extension but CLOSED for modification

# ❌ BAD: Need to modify class to add new discount types
class DiscountCalculatorBad:
    def calculate(self, price, discount_type):
        if discount_type == "percentage":
            return price * 0.9
        elif discount_type == "fixed":
            return price - 10
        elif discount_type == "seasonal":  # Need to modify class!
            return price * 0.8
        return price


# ✅ GOOD: Use inheritance/polymorphism to extend
from abc import ABC, abstractmethod

class Discount(ABC):
    @abstractmethod
    def apply(self, price):
        pass


class PercentageDiscount(Discount):
    def __init__(self, percentage):
        self.percentage = percentage
    
    def apply(self, price):
        return price * (1 - self.percentage)


class FixedDiscount(Discount):
    def __init__(self, amount):
        self.amount = amount
    
    def apply(self, price):
        return price - self.amount


class SeasonalDiscount(Discount):
    """New discount type - no modification to existing code!"""
    def apply(self, price):
        return price * 0.8


class DiscountCalculator:
    def calculate(self, price, discount: Discount):
        return discount.apply(price)


# Usage
calc = DiscountCalculator()
print(f"Original: $100")
print(f"10% off: ${calc.calculate(100, PercentageDiscount(0.1))}")
print(f"$10 off: ${calc.calculate(100, FixedDiscount(10))}")
print(f"Seasonal: ${calc.calculate(100, SeasonalDiscount())}")


# ============================================================================
# 3. LISKOV SUBSTITUTION PRINCIPLE (LSP)
# ============================================================================
# Subclasses should be substitutable for their base classes

# ❌ BAD: Square violates LSP (changes behavior unexpectedly)
class RectangleBad:
    def __init__(self, width, height):
        self.width = width
        self.height = height
    
    def set_width(self, width):
        self.width = width
    
    def set_height(self, height):
        self.height = height
    
    def area(self):
        return self.width * self.height


class SquareBad(RectangleBad):
    def set_width(self, width):
        self.width = width
        self.height = width  # Violates LSP!
    
    def set_height(self, height):
        self.width = height  # Violates LSP!
        self.height = height


# ✅ GOOD: Separate hierarchies
class Shape(ABC):
    @abstractmethod
    def area(self):
        pass


class Rectangle(Shape):
    def __init__(self, width, height):
        self.width = width
        self.height = height
    
    def area(self):
        return self.width * self.height


class Square(Shape):
    def __init__(self, side):
        self.side = side
    
    def area(self):
        return self.side ** 2


# Usage - both work correctly
shapes = [Rectangle(5, 3), Square(4)]
for shape in shapes:
    print(f"Area: {shape.area()}")


# ============================================================================
# 4. INTERFACE SEGREGATION PRINCIPLE (ISP)
# ============================================================================
# Clients should not be forced to depend on interfaces they don't use

# ❌ BAD: Fat interface forces unnecessary implementations
class WorkerBad(ABC):
    @abstractmethod
    def work(self):
        pass

    @abstractmethod
    def eat(self):
        pass

    @abstractmethod
    def sleep(self):
        pass


class HumanWorkerBad(WorkerBad):
    def work(self):
        return "Human working"

    def eat(self):
        return "Human eating"

    def sleep(self):
        return "Human sleeping"


class RobotWorkerBad(WorkerBad):
    def work(self):
        return "Robot working"

    def eat(self):
        return "Robots don't eat!"  # Forced to implement!

    def sleep(self):
        return "Robots don't sleep!"  # Forced to implement!


# ✅ GOOD: Segregated interfaces
class Workable(ABC):
    @abstractmethod
    def work(self):
        pass


class Eatable(ABC):
    @abstractmethod
    def eat(self):
        pass


class Sleepable(ABC):
    @abstractmethod
    def sleep(self):
        pass


class HumanWorker(Workable, Eatable, Sleepable):
    def work(self):
        return "Human working"

    def eat(self):
        return "Human eating"

    def sleep(self):
        return "Human sleeping"


class RobotWorker(Workable):
    """Only implements what it needs"""
    def work(self):
        return "Robot working"


# Usage
human = HumanWorker()
robot = RobotWorker()

print(human.work())
print(human.eat())
print(robot.work())
# robot.eat()  # ✅ Not available - correct!


# ============================================================================
# 5. DEPENDENCY INVERSION PRINCIPLE (DIP)
# ============================================================================
# High-level modules should not depend on low-level modules.
# Both should depend on abstractions.

# ❌ BAD: High-level class depends on low-level implementation
class MySQLDatabaseBad:
    def save(self, data):
        print(f"Saving to MySQL: {data}")


class UserServiceBad:
    def __init__(self):
        self.db = MySQLDatabaseBad()  # Tight coupling!

    def save_user(self, user):
        self.db.save(user)


# ✅ GOOD: Depend on abstraction
class Database(ABC):
    @abstractmethod
    def save(self, data):
        pass


class MySQLDatabase(Database):
    def save(self, data):
        print(f"Saving to MySQL: {data}")


class PostgreSQLDatabase(Database):
    def save(self, data):
        print(f"Saving to PostgreSQL: {data}")


class MongoDBDatabase(Database):
    def save(self, data):
        print(f"Saving to MongoDB: {data}")


class UserService:
    def __init__(self, database: Database):
        self.db = database  # Depends on abstraction!

    def save_user(self, user):
        self.db.save(user)


# Usage - easy to switch databases!
mysql_service = UserService(MySQLDatabase())
postgres_service = UserService(PostgreSQLDatabase())
mongo_service = UserService(MongoDBDatabase())

mysql_service.save_user("Bharath")
postgres_service.save_user("Alice")
mongo_service.save_user("Bob")


# ============================================================================
# REAL-WORLD EXAMPLE: E-COMMERCE SYSTEM
# ============================================================================

print("\n" + "="*50)
print("REAL-WORLD EXAMPLE: E-Commerce System")
print("="*50)

# Applying all SOLID principles

# 1. SRP - Each class has one responsibility
class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price


class Order:
    def __init__(self):
        self.items = []

    def add_item(self, product, quantity):
        self.items.append({"product": product, "quantity": quantity})

    def get_total(self):
        return sum(item["product"].price * item["quantity"] for item in self.items)


# 2. OCP - Open for extension
class PaymentProcessor(ABC):
    @abstractmethod
    def process(self, amount):
        pass


class CreditCardProcessor(PaymentProcessor):
    def process(self, amount):
        return f"Processed ${amount} via Credit Card"


class PayPalProcessor(PaymentProcessor):
    def process(self, amount):
        return f"Processed ${amount} via PayPal"


# 3. LSP - All processors can substitute PaymentProcessor
# 4. ISP - Interfaces are focused
class Notifiable(ABC):
    @abstractmethod
    def notify(self, message):
        pass


class EmailNotifier(Notifiable):
    def notify(self, message):
        return f"Email sent: {message}"


class SMSNotifier(Notifiable):
    def notify(self, message):
        return f"SMS sent: {message}"


# 5. DIP - OrderService depends on abstractions
class OrderService:
    def __init__(self, payment_processor: PaymentProcessor, notifier: Notifiable):
        self.payment_processor = payment_processor
        self.notifier = notifier

    def checkout(self, order: Order):
        total = order.get_total()
        payment_result = self.payment_processor.process(total)
        notification = self.notifier.notify(f"Order confirmed! Total: ${total}")
        return f"{payment_result}\n{notification}"


# Usage
order = Order()
order.add_item(Product("Laptop", 1000), 1)
order.add_item(Product("Mouse", 25), 2)

# Easy to swap implementations!
service1 = OrderService(CreditCardProcessor(), EmailNotifier())
service2 = OrderService(PayPalProcessor(), SMSNotifier())

print("\nOrder 1:")
print(service1.checkout(order))

print("\nOrder 2:")
print(service2.checkout(order))


# ============================================================================
# EXERCISES
# ============================================================================

print("\n" + "="*50)
print("EXERCISES")
print("="*50)

# Exercise 1: Apply SRP
class Logger:
    """Single responsibility: logging"""
    def log(self, message):
        print(f"[LOG] {message}")


class FileStorage:
    """Single responsibility: file operations"""
    def __init__(self, logger: Logger):
        self.logger = logger

    def save(self, filename, content):
        self.logger.log(f"Saving to {filename}")
        # Actual save logic here
        return f"Saved to {filename}"


logger = Logger()
storage = FileStorage(logger)
print(f"✅ Exercise 1: {storage.save('data.txt', 'Hello')}")


# Exercise 2: Apply OCP and DIP
class TaxCalculator(ABC):
    @abstractmethod
    def calculate(self, amount):
        pass


class USTaxCalculator(TaxCalculator):
    def calculate(self, amount):
        return amount * 0.07


class EUTaxCalculator(TaxCalculator):
    def calculate(self, amount):
        return amount * 0.20


class PriceCalculator:
    def __init__(self, tax_calculator: TaxCalculator):
        self.tax_calculator = tax_calculator

    def get_final_price(self, base_price):
        tax = self.tax_calculator.calculate(base_price)
        return base_price + tax


us_calc = PriceCalculator(USTaxCalculator())
eu_calc = PriceCalculator(EUTaxCalculator())

print(f"✅ Exercise 2: US price for $100: ${us_calc.get_final_price(100):.2f}")
print(f"✅ Exercise 2: EU price for $100: ${eu_calc.get_final_price(100):.2f}")


print("\n✅ Lesson 14 Complete! You understand SOLID principles!")
print("Next: Lesson 15 - Design Patterns")

