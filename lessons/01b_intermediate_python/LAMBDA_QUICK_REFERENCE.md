# Lambda Functions - Quick Reference Guide

## 🎯 What is Lambda?
Lambda is a way to create small, anonymous functions in Python using a single expression.

**Syntax:** `lambda arguments: expression`

---

## 📚 Common Use Cases (Real-World Examples)

### 1. **Sorting Lists of Dictionaries** ⭐⭐⭐ (VERY COMMON!)
```python
employees = [
    {"name": "Alice", "salary": 70000},
    {"name": "Bob", "salary": 50000},
    {"name": "Charlie", "salary": 90000}
]

# Sort by salary
sorted_by_salary = sorted(employees, key=lambda emp: emp["salary"])

# Sort by name
sorted_by_name = sorted(employees, key=lambda emp: emp["name"])
```

### 2. **Sorting Tuples** ⭐⭐⭐ (INTERVIEW FAVORITE!)
```python
students = [("Alice", 85), ("Bob", 92), ("Charlie", 78)]

# Sort by grade (second element)
sorted_students = sorted(students, key=lambda x: x[1], reverse=True)
```

### 3. **Finding Min/Max with Custom Key** ⭐⭐⭐
```python
products = [
    {"name": "Laptop", "price": 1000},
    {"name": "Mouse", "price": 25}
]

cheapest = min(products, key=lambda p: p["price"])
most_expensive = max(products, key=lambda p: p["price"])
```

### 4. **Map - Transform Data** ⭐⭐⭐
```python
# Convert to uppercase
names = ["alice", "bob", "charlie"]
upper_names = list(map(lambda name: name.upper(), names))

# Calculate squares
numbers = [1, 2, 3, 4, 5]
squares = list(map(lambda x: x ** 2, numbers))
```

### 5. **Filter - Select Data** ⭐⭐⭐
```python
# Filter even numbers
numbers = [1, 2, 3, 4, 5, 6]
evens = list(filter(lambda x: x % 2 == 0, numbers))

# Filter by condition
employees = [{"name": "Alice", "salary": 70000}, ...]
high_earners = list(filter(lambda e: e["salary"] > 60000, employees))
```

### 6. **Reduce - Aggregate Data** ⭐⭐
```python
from functools import reduce

# Sum all numbers
numbers = [1, 2, 3, 4, 5]
total = reduce(lambda acc, x: acc + x, numbers)

# Calculate product
product = reduce(lambda acc, x: acc * x, numbers)
```

### 7. **Sorting by Multiple Criteria** ⭐⭐⭐ (ADVANCED!)
```python
people = [
    {"name": "Alice", "city": "NYC", "age": 30},
    {"name": "Bob", "city": "LA", "age": 25}
]

# Sort by city, then by age
sorted_people = sorted(people, key=lambda p: (p["city"], p["age"]))
```

### 8. **Conditional Logic in Lambda** ⭐⭐
```python
# Apply different discounts
prices = [100, 250, 500, 1000]
discounted = list(map(lambda p: p * 0.9 if p > 500 else p * 0.95, prices))
```

### 9. **Chaining Operations** ⭐⭐⭐ (DATA PIPELINE!)
```python
# Get names of top earners
result = list(map(
    lambda e: e["name"],
    sorted(
        filter(lambda e: e["salary"] > 60000, employees),
        key=lambda e: e["salary"],
        reverse=True
    )[:3]
))
```

### 10. **With groupby** ⭐⭐ (ADVANCED!)
```python
from itertools import groupby

students = [{"name": "Alice", "grade": "A"}, ...]
sorted_students = sorted(students, key=lambda s: s["grade"])

for grade, group in groupby(sorted_students, key=lambda s: s["grade"]):
    print(f"Grade {grade}: {list(group)}")
```

---

## ✅ When to USE Lambda

- ✅ Simple, one-line operations
- ✅ Sorting with custom keys
- ✅ Map/filter/reduce operations
- ✅ Callback functions
- ✅ When function is used only once

---

## ❌ When NOT to Use Lambda

- ❌ Complex logic (use `def` instead)
- ❌ Multiple statements (impossible in lambda)
- ❌ When you need docstrings
- ❌ When readability suffers
- ❌ When you need to reuse the function

---

## 🎯 Lambda vs Regular Function

```python
# ❌ BAD: Complex lambda
complex = lambda x: x ** 2 if x > 0 else -x ** 2 if x < 0 else 0

# ✅ GOOD: Use regular function
def complex_function(x):
    if x > 0:
        return x ** 2
    elif x < 0:
        return -x ** 2
    else:
        return 0
```

---

## 💡 Pro Tips

1. **Lambda is limited to ONE expression** (no statements like `print`, `return`, etc.)
2. **Lambda can't have docstrings** (use `def` if documentation needed)
3. **Readability matters** - If lambda is hard to read, use `def`
4. **Lambda creates a function object** - Can be assigned to variables
5. **Use parentheses for clarity** - `(lambda x: x + 1)(5)` calls lambda immediately

---

## 🔥 Most Common Interview Questions

### Q1: Sort list of tuples by second element
```python
data = [("Alice", 85), ("Bob", 92), ("Charlie", 78)]
sorted_data = sorted(data, key=lambda x: x[1], reverse=True)
```

### Q2: Filter and transform
```python
# Get squares of even numbers
numbers = [1, 2, 3, 4, 5, 6]
result = list(map(lambda x: x**2, filter(lambda x: x % 2 == 0, numbers)))
```

### Q3: Sort dictionary by value
```python
d = {"a": 3, "b": 1, "c": 2}
sorted_dict = dict(sorted(d.items(), key=lambda item: item[1]))
```

---

## 📖 Remember

> "Lambda is just a tool. Use it when it makes code clearer, not more complex."
> - Zen of Python: "Readability counts"

---

**See `08_functions.py` for complete examples and exercises!**

