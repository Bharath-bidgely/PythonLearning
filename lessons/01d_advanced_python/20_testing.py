"""
Lesson 20: Testing (unittest & pytest)
=======================================
Learn how to write tests to ensure code quality and catch bugs early.

WHY TESTING?
- Catch bugs early
- Ensure code works as expected
- Enable refactoring with confidence
- Document expected behavior
- Improve code quality
"""

import unittest
from unittest.mock import Mock, patch, MagicMock

# ============================================================================
# CODE TO TEST
# ============================================================================

def add(a, b):
    """Simple function to test"""
    return a + b


def divide(a, b):
    """Function that can raise exception"""
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b


class Calculator:
    """Class to test"""
    
    def __init__(self):
        self.history = []
    
    def add(self, a, b):
        result = a + b
        self.history.append(f"{a} + {b} = {result}")
        return result
    
    def multiply(self, a, b):
        result = a * b
        self.history.append(f"{a} * {b} = {result}")
        return result
    
    def get_history(self):
        return self.history


# ============================================================================
# 1. UNITTEST - BASIC TESTS
# ============================================================================

class TestMathFunctions(unittest.TestCase):
    """Test case for math functions"""
    
    def test_add_positive_numbers(self):
        """Test adding positive numbers"""
        result = add(2, 3)
        self.assertEqual(result, 5)
    
    def test_add_negative_numbers(self):
        """Test adding negative numbers"""
        result = add(-2, -3)
        self.assertEqual(result, -5)
    
    def test_divide_normal(self):
        """Test normal division"""
        result = divide(10, 2)
        self.assertEqual(result, 5)
    
    def test_divide_by_zero(self):
        """Test division by zero raises exception"""
        with self.assertRaises(ValueError):
            divide(10, 0)


# ============================================================================
# 2. UNITTEST - SETUP AND TEARDOWN
# ============================================================================

class TestCalculator(unittest.TestCase):
    """Test case for Calculator class"""
    
    def setUp(self):
        """Run before each test"""
        self.calc = Calculator()
    
    def tearDown(self):
        """Run after each test"""
        self.calc = None
    
    def test_add(self):
        """Test addition"""
        result = self.calc.add(5, 3)
        self.assertEqual(result, 8)
    
    def test_multiply(self):
        """Test multiplication"""
        result = self.calc.multiply(4, 5)
        self.assertEqual(result, 20)
    
    def test_history(self):
        """Test history tracking"""
        self.calc.add(2, 3)
        self.calc.multiply(4, 5)
        history = self.calc.get_history()
        self.assertEqual(len(history), 2)
        self.assertIn("2 + 3 = 5", history)


# ============================================================================
# 3. ASSERTIONS
# ============================================================================

class TestAssertions(unittest.TestCase):
    """Demonstrate different assertions"""
    
    def test_equality(self):
        self.assertEqual(1 + 1, 2)
        self.assertNotEqual(1 + 1, 3)
    
    def test_boolean(self):
        self.assertTrue(True)
        self.assertFalse(False)
    
    def test_none(self):
        self.assertIsNone(None)
        self.assertIsNotNone("value")
    
    def test_membership(self):
        self.assertIn(1, [1, 2, 3])
        self.assertNotIn(4, [1, 2, 3])
    
    def test_comparison(self):
        self.assertGreater(5, 3)
        self.assertLess(3, 5)
        self.assertGreaterEqual(5, 5)
        self.assertLessEqual(3, 5)
    
    def test_type(self):
        self.assertIsInstance("hello", str)
        self.assertIsInstance(123, int)


# ============================================================================
# 4. MOCKING - TESTING WITH DEPENDENCIES
# ============================================================================

class EmailService:
    """Service with external dependency"""
    
    def send_email(self, to, subject, body):
        """Send email (would normally call external API)"""
        # In real code, this would call an email API
        print(f"Sending email to {to}: {subject}")
        return True


class UserService:
    """Service that depends on EmailService"""
    
    def __init__(self, email_service):
        self.email_service = email_service
    
    def register_user(self, email, name):
        """Register user and send welcome email"""
        # Save user to database (simplified)
        user = {"email": email, "name": name}
        
        # Send welcome email
        self.email_service.send_email(
            to=email,
            subject="Welcome!",
            body=f"Hello {name}, welcome to our service!"
        )
        
        return user


class TestUserService(unittest.TestCase):
    """Test UserService with mocked EmailService"""
    
    def test_register_user(self):
        """Test user registration with mock email service"""
        # Create mock
        mock_email_service = Mock()
        mock_email_service.send_email.return_value = True
        
        # Create service with mock
        user_service = UserService(mock_email_service)
        
        # Test
        user = user_service.register_user("test@example.com", "Bharath")
        
        # Assertions
        self.assertEqual(user["email"], "test@example.com")
        self.assertEqual(user["name"], "Bharath")
        
        # Verify mock was called correctly
        mock_email_service.send_email.assert_called_once()
        mock_email_service.send_email.assert_called_with(
            to="test@example.com",
            subject="Welcome!",
            body="Hello Bharath, welcome to our service!"
        )


# ============================================================================
# 5. PATCHING - MOCKING EXTERNAL CALLS
# ============================================================================

import requests

def get_user_data(user_id):
    """Fetch user data from API"""
    response = requests.get(f"https://api.example.com/users/{user_id}")
    return response.json()


class TestAPICall(unittest.TestCase):
    """Test API calls with patching"""
    
    @patch('requests.get')
    def test_get_user_data(self, mock_get):
        """Test API call with mocked response"""
        # Setup mock response
        mock_response = Mock()
        mock_response.json.return_value = {"id": 1, "name": "Bharath"}
        mock_get.return_value = mock_response
        
        # Test
        user = get_user_data(1)
        
        # Assertions
        self.assertEqual(user["id"], 1)
        self.assertEqual(user["name"], "Bharath")
        mock_get.assert_called_once_with("https://api.example.com/users/1")


# ============================================================================
# 6. PYTEST - MODERN TESTING FRAMEWORK
# ============================================================================

"""
pytest is more modern and Pythonic than unittest

Install: pip install pytest

Run tests: pytest test_file.py

PYTEST ADVANTAGES:
- Simpler syntax (no classes required)
- Better assertion messages
- Fixtures for setup/teardown
- Parametrized tests
- Better plugin ecosystem
"""

# Example pytest tests (would be in separate file)
"""
# test_calculator.py

def test_add():
    assert add(2, 3) == 5

def test_divide():
    assert divide(10, 2) == 5

def test_divide_by_zero():
    import pytest
    with pytest.raises(ValueError):
        divide(10, 0)

# Parametrized test
@pytest.mark.parametrize("a,b,expected", [
    (2, 3, 5),
    (0, 0, 0),
    (-1, 1, 0),
    (10, -5, 5)
])
def test_add_parametrized(a, b, expected):
    assert add(a, b) == expected

# Fixture
@pytest.fixture
def calculator():
    return Calculator()

def test_calculator_add(calculator):
    assert calculator.add(2, 3) == 5
"""


# ============================================================================
# 7. TEST-DRIVEN DEVELOPMENT (TDD)
# ============================================================================

"""
TDD Process:
1. Write test (it fails - RED)
2. Write minimal code to pass test (GREEN)
3. Refactor code (REFACTOR)
4. Repeat

Example TDD workflow:

# Step 1: Write failing test
def test_is_palindrome():
    assert is_palindrome("racecar") == True
    assert is_palindrome("hello") == False

# Step 2: Write minimal code
def is_palindrome(text):
    return text == text[::-1]

# Step 3: Refactor if needed
def is_palindrome(text):
    text = text.lower().replace(" ", "")
    return text == text[::-1]
"""


# ============================================================================
# EXERCISES
# ============================================================================

print("\n" + "="*50)
print("EXERCISES")
print("="*50)

# Exercise 1: Test a string utility function
def reverse_string(s):
    """Reverse a string"""
    return s[::-1]


class TestStringUtils(unittest.TestCase):
    def test_reverse_string(self):
        self.assertEqual(reverse_string("hello"), "olleh")
        self.assertEqual(reverse_string(""), "")
        self.assertEqual(reverse_string("a"), "a")


print("✅ Exercise 1: String utility tests")


# Exercise 2: Test a class with state
class BankAccount:
    def __init__(self, balance=0):
        self.balance = balance

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Amount must be positive")
        self.balance += amount

    def withdraw(self, amount):
        if amount > self.balance:
            raise ValueError("Insufficient funds")
        self.balance -= amount


class TestBankAccount(unittest.TestCase):
    def setUp(self):
        self.account = BankAccount(100)

    def test_deposit(self):
        self.account.deposit(50)
        self.assertEqual(self.account.balance, 150)

    def test_withdraw(self):
        self.account.withdraw(30)
        self.assertEqual(self.account.balance, 70)

    def test_withdraw_insufficient_funds(self):
        with self.assertRaises(ValueError):
            self.account.withdraw(200)


print("✅ Exercise 2: BankAccount tests")


# Exercise 3: Test with mocking
class WeatherService:
    def get_temperature(self, city):
        # Would call external API
        pass


class WeatherApp:
    def __init__(self, weather_service):
        self.weather_service = weather_service

    def is_hot(self, city):
        temp = self.weather_service.get_temperature(city)
        return temp > 30


class TestWeatherApp(unittest.TestCase):
    def test_is_hot(self):
        mock_service = Mock()
        mock_service.get_temperature.return_value = 35

        app = WeatherApp(mock_service)
        result = app.is_hot("Bangalore")

        self.assertTrue(result)
        mock_service.get_temperature.assert_called_with("Bangalore")


print("✅ Exercise 3: Weather app tests with mocking")


# ============================================================================
# RUN TESTS
# ============================================================================

if __name__ == '__main__':
    # Run all tests
    print("\nRunning all tests...")
    unittest.main(argv=[''], verbosity=2, exit=False)


# ============================================================================
# KEY TAKEAWAYS
# ============================================================================

print("\n" + "="*50)
print("KEY TAKEAWAYS")
print("="*50)
print("""
1. TESTING BASICS:
   - Write tests for all critical code
   - Test edge cases and error conditions
   - Keep tests simple and focused
   - Use descriptive test names

2. UNITTEST vs PYTEST:
   - unittest: Built-in, class-based
   - pytest: Modern, simpler syntax, better features
   - Both are widely used

3. MOCKING:
   - Use mocks for external dependencies
   - Mock API calls, database queries, file I/O
   - Verify mock calls with assertions

4. BEST PRACTICES:
   - Follow AAA pattern: Arrange, Act, Assert
   - One assertion per test (when possible)
   - Use setUp/tearDown for common setup
   - Test behavior, not implementation
   - Aim for high code coverage (80%+)

5. TDD BENEFITS:
   - Better code design
   - Fewer bugs
   - Confidence in refactoring
   - Living documentation

6. COMMON PATTERNS:
   - Unit tests: Test individual functions/methods
   - Integration tests: Test components together
   - End-to-end tests: Test entire system
   - Regression tests: Prevent old bugs from returning
""")

print("\n✅ Lesson 20 Complete! You understand testing!")
print("\n🎉🎉🎉 CONGRATULATIONS! 🎉🎉🎉")
print("You've completed the ENTIRE Python curriculum!")
print("\nYou now know:")
print("  ✅ Core Python (variables, loops, functions)")
print("  ✅ Intermediate Python (error handling, file I/O, modules)")
print("  ✅ OOP (classes, inheritance, SOLID, design patterns)")
print("  ✅ Advanced Python (decorators, generators, threading, async, testing)")
print("\nYou're ready for specialized tracks:")
print("  📊 Data Analysis")
print("  🌐 Backend Development")
print("  🤖 AI/ML")
print("  ⚙️ Automation")
print("\nKeep coding! 🚀")

