# Library System

A small library management system in Python, built to practice object-oriented programming.

## Features
- Check out and return books and DVDs
- Members can borrow and give back items
- Search the library by title
- Custom errors for invalid actions (double checkout, returning an item that isn't out, item not found)

## Project structure
| File | What it contains |
|---|---|
| `Item.py` | Abstract base class with shared checkout, return, and status logic |
| `Book.py` | `Book` class (inherits from `Item`), 21-day loan |
| `DVD.py` | `DVD` class (inherits from `Item`), 7-day loan |
| `Member.py` | `Member` class that holds a list of borrowed items |
| `Library.py` | `Library` class that stores items and supports search |
| `exceptions.py` | Custom exceptions: `LibraryError`, `AlreadyCheckedOut`, `NotCheckedOut`, `ItemNotFound` |
| `main.py` | Example usage |

## OOP concepts practiced
- **Inheritance:** `Book` and `DVD` inherit from `Item`, using `super()`
- **Abstract classes:** `Item` can't be created directly; every subclass must define `loan_days()`
- **Polymorphism:** `loan_days()` returns a different value for each item type
- **Dunder methods:** `__str__`, `__repr__`, `__eq__`, `__lt__`, `__len__`, `__getitem__`, `__contains__`, `__iter__`
- **Custom exceptions:** a small error hierarchy under `LibraryError`
- **Composition:** a `Member` and a `Library` each hold collections of `Item` objects

## Example
```python
lib = Library()
lib.add(Book("Dune", "Herbert"))
lib.add(DVD("Inception", "Nolan", 148))

print(len(lib))          # 2
print("Dune" in lib)     # True
for item in lib:
    print(item)
```

## How to run
```
python main.py
```