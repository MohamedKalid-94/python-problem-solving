# Phase 8 - Object-Oriented Programming

## Overview

Object-oriented programming (OOP) organizes code into **classes** that bundle data (attributes) and behavior (methods). This phase covers classes and objects, methods, constructors, inheritance, polymorphism, encapsulation, abstraction, magic methods and dataclasses, and ends with an Employee Management System that uses all of them.

## What You Will Learn

- Classes, objects, class attributes and instance attributes
- Instance methods, class methods and static methods
- Constructors (`__init__`): default, parameterized, default values
- Inheritance: single, multilevel, multiple, overriding, `super()`
- Polymorphism: overriding, duck typing, built-in polymorphism
- Encapsulation: public, protected (`_x`), private (`__x`), getters and setters
- Abstraction with `ABC` and `@abstractmethod`
- Magic methods: `__init__`, `__str__`, `__repr__`, `__len__`, `__add__`, `__eq__`
- Dataclasses: defaults, `field(default_factory=...)`, comparison, `order=True`
- A complete mini project

## Folder Structure

```
phase_08_object_oriented_programming/
├── 01_classes_objects_complete.py
├── 02_methods_complete.py
├── 03_constructors_complete.py
├── 04_inheritance_complete.py
├── 05_polymorphism_complete.py
├── 06_encapsulation_complete.py
├── 07_abstraction_complete.py
├── 08_magic_methods_complete.py
├── 09_dataclasses_complete.py
├── 10_oop_real_world_problems_complete.py
├── README.md
├── notes.md
├── practice.md
└── interview_qanda.md
```

## What Is In Each File

| File | Classes and examples |
|---|---|
| 01 Classes and objects | `Student` with class attribute `school_name`, two objects, `display()` |
| 02 Methods | `Student.is_pass`, `Employee.display`, `Company.display_company` (`@classmethod`), `Calculator` (`@staticmethod`), `BankAccount` (deposit / withdraw), `ShoppingCart` |
| 03 Constructors | `Student()` default, `Employee(name, salary)`, `Product(name, price=0)`, `Car`, `BankAccount`, `User(username, email, active=True)` |
| 04 Inheritance | `Animal` → `Dog`, `Vehicle` → `Car` → `SportsCar`, `Smartphone(Camera, MusicPlayer)`, `Manager.work` override, `Developer(Person)` with `super()`, `SavingsAccount(Account)` |
| 05 Polymorphism | `Dog` / `Cat` sounds, duck typing (`Bird`, `Fish`), shape `area()`, `Developer` / `Tester`, `len()`, payments (`CreditCardPayment`, `UPIPayment`, `WalletPayment`) |
| 06 Encapsulation | `Student.marks` (public), `Employee._salary` (protected), `BankAccount.__balance` (private), `Product.get_price` / `set_price`, `User.set_username`, `ATMAccount` |
| 07 Abstraction | `Shape(ABC)` with `Circle`, `Animal`, `Payment`, `Employee`, `Vehicle`, `Notification` (Email, SMS, Push) |
| 08 Magic methods | `Student.__init__`, `Employee.__str__`, `Product.__repr__`, `ShoppingCart.__len__`, `Salary.__add__`, `User.__eq__`, `BankAccount` |
| 09 Dataclasses | `Student`, `Employee` defaults, `ShoppingCart` with `field`, `Product` comparison, `Player(order=True)`, `User` |
| 10 Real world | `Address` dataclass, abstract `Employee`, `Developer` / `Tester` / `Manager`, `EmployeeManagementSystem` |

## Expected Results of the Small Examples

| Example | Output |
|---|---|
| `BankAccount("Kalid", 10000)`, deposit 2500, withdraw 3000 | balance `9500` |
| `SavingsAccount("SB1001", 50000, 6.5).calculate_interest()` | `3250.0` |
| `Circle(5).area()` in file 07 | `78.5` |
| `Salary(50000) + Salary(30000)` | `₹80000` |
| `user1 == user2` (same username) / `user1 == user3` | `True` / `False` |
| `Product("Laptop", 75000) == Product("Laptop", 75000)` | `True` |
| sorted `Player` list | Alice (75), David (82), John (90), Kalid (98) |
| bonuses: Developer 90000, Tester 70000, Manager 120000 | `18000.0`, `10500.0`, `30000.0` |
| `developer == another_developer` (same `emp_id`) / `developer == tester` | `True` / `False` |

## How to Run

```
cd code/phase_08_object_oriented_programming
python 04_inheritance_complete.py
```

## Things to Know About These Files

- **Negative amounts:** `ATMAccount.withdraw(-500)` passes `amount <= balance` and **adds** 500. `BankAccount.deposit(-500)` reduces the balance. Always reject amounts `<= 0`.
- **`__eq__` without `__hash__`:** `User`, `BankAccount` and `Employee` define `__eq__`, so Python removes the default `__hash__`. `{User("a")}` raises `TypeError: unhashable type`. Define `__hash__` from the same field.
- **`__eq__` with other types:** `User("a") == 5` raises `AttributeError`. Return `NotImplemented` when `other` is not the same type.
- **`__add__`:** `Salary(1) + 5` raises `AttributeError`, and `sum([Salary(1), Salary(2)])` fails because there is no `__radd__`. `BankAccount.__add__` returns a fake account named `"TOTAL"`.
- **Shape areas:** in file 05 `Circle`, `Rectangle` and `Triangle` only print a formula as text. They do not take dimensions or calculate. File 07 uses `3.14` and prints. Use `math.pi` and **return** the value.
- **Getters and setters** in file 06 are the Java style. In Python the usual tool is `@property` with a setter.
- **Private is not private:** `__balance` is renamed to `_BankAccount__balance`. It stops accidents, not access.
- **Methods print instead of return**, so results cannot be tested with `assert`.
- **Not covered in these files:** `@property`, `isinstance` / `issubclass`, `__mro__` and the diamond problem, the shared mutable class attribute trap, `__hash__`, `frozen=True`, `__post_init__`, and the error you get when you try to instantiate an abstract class.

## Skills After This Phase

- Design classes with clear attributes and methods
- Use inheritance, polymorphism and abstraction appropriately
- Protect data with encapsulation
- Customize objects with magic methods
- Use dataclasses for simple data holders
- Build a small system from several cooperating classes