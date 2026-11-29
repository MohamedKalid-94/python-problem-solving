# Notes - Object-Oriented Programming

## 1. Classes and Objects

```python
class Student:
    school_name = "Python Academy"        # class attribute (shared)

    def __init__(self, name, age):
        self.name = name                  # instance attributes (per object)
        self.age = age
```

- **Class** = blueprint. **Object** = one thing built from it: `Student("Kalid", 25)`.
- **Instance attribute** (`self.name`): each object has its own.
- **Class attribute** (`school_name`): one value shared by all objects. Read it with `Student.school_name`.
- Assigning `student.school_name = "X"` creates an instance attribute for that object only. It does not change the class.
- **Trap:** a mutable class attribute such as `items = []` is shared by all objects. Create lists and dicts in `__init__`.

## 2. Methods

| Kind | Decorator | First parameter | Example |
|---|---|---|---|
| Instance | none | `self` | `student.is_pass()` |
| Class | `@classmethod` | `cls` | `Company.display_company()` |
| Static | `@staticmethod` | none | `Calculator.add(10, 20)` |

- `student.display()` is the same as `Student.display(student)`.
- A **class method** can read or change class attributes and is used for alternative constructors.
- A **static method** is a plain function placed inside the class because it belongs to the topic.
- Objects can interact: `account.deposit(2500)` changes `account.balance`.
- Validate input. A negative `withdraw(-500)` would **increase** the balance:

```python
def withdraw(self, amount):
    if amount <= 0 or amount > self.balance:
        raise ValueError("invalid amount")
    self.balance -= amount
```

- Prefer methods that **return** values (and `raise` errors) over methods that only `print`.

## 3. Constructors

- `__init__` runs when an object is created. It sets up the attributes.
- Default constructor example: `Student()` sets `name="Kalid"`, `age=25`.
- Parameterized: `Employee("Alice", 65000)`.
- Default values: `Product("Mouse")` gets `price=0`. `User("kalid", "k@x.com")` gets `active=True`.
- `__init__` returns `None`.
- **Never** use a mutable default argument (`def __init__(self, items=[])`). The default list is shared. Use `items=None` and create a new list inside.
- Validate in `__init__` so invalid objects cannot exist.

## 4. Inheritance

```python
class Developer(Person):
    def __init__(self, name, language):
        super().__init__(name)
        self.language = language
```

| Type | Example |
|---|---|
| Single | `Dog(Animal)` |
| Multilevel | `Vehicle` → `Car` → `SportsCar` |
| Multiple | `Smartphone(Camera, MusicPlayer)` |

- The child gets all methods of the parent (`dog.eat()`).
- **Overriding:** the child defines a method with the same name (`Manager.work`).
- `super()` calls the parent. `super().display()` then adds more output.
- `SavingsAccount(Account)` adds `interest_rate` and `calculate_interest()` (`50000 * 6.5 / 100 = 3250.0`).
- **MRO:** the search order for methods, visible with `Smartphone.__mro__`. In multiple inheritance, Python looks left to right.
- `isinstance(obj, Class)` and `issubclass(Child, Parent)` test the "is-a" relation.
- Use inheritance for "is-a" (a Developer is an Employee). For "has-a", use composition (an Employee **has** an `Address`).

## 5. Polymorphism

- The same call works on different objects, each doing its own thing: `animal.sound()` for `Dog` and `Cat`.
- **Duck typing:** `show_movement(animal)` calls `animal.move()`. `Bird` and `Fish` need no common parent.
- **With inheritance:** a list `[Developer(), Tester()]` can be looped with `employee.work()`.
- **Built-in:** `len()` works on lists and strings. `+` works on numbers, strings and lists.
- A function such as `process_payment(method, amount)` works with any class that has `pay(amount)`, so new payment types need no change to it.
- In file 05 the shape classes only print formulas. A real version stores dimensions and **returns** an area:

```python
class Circle:
    def __init__(self, radius):
        self.radius = radius
    def area(self):
        return math.pi * self.radius ** 2
```

## 6. Encapsulation

| Name | Meaning | Example |
|---|---|---|
| `name` | public | `student.marks` |
| `_name` | internal / "protected" by convention | `employee._salary` |
| `__name` | name-mangled to `_Class__name` | `account.__balance` |

- Python does not enforce access. A single underscore is a polite request. A double underscore makes accidental access harder: `account._BankAccount__balance` still works.
- **Getter / setter** methods give control and validation: `set_price(-100)` is rejected.
- The Pythonic way is `@property`:

```python
@property
def price(self):
    return self._price

@price.setter
def price(self, value):
    if value <= 0:
        raise ValueError("price must be positive")
    self._price = value
```

- `product.price = 80000` runs the setter.
- Validation example: usernames must have at least 4 characters.
- Rejecting bad input silently (`if amount > 0:` with no `else`) hides bugs. Raise an error.

## 7. Abstraction

```python
from abc import ABC, abstractmethod

class Shape(ABC):
    @abstractmethod
    def area(self):
        pass
```

- An abstract class defines **what** children must do, not how.
- `Shape()` raises `TypeError`, and so does a child that does not implement all abstract methods.
- Concrete classes (`Circle`, `Dog`, `CreditCard`, `Developer`, `Car`, `EmailNotification`) implement the methods.
- Runtime polymorphism: `send_notification(notification, message)` works with Email, SMS or Push.
- Circle area should use `math.pi` (the file uses `3.14`, which gives `78.5` for radius 5) and return the value.

## 8. Magic Methods

| Method | Called by | Example |
|---|---|---|
| `__init__` | `Student("Kalid", 92)` | sets up the object |
| `__str__` | `print(obj)` | readable text for users |
| `__repr__` | `repr(obj)`, lists, debugging | `Product('Laptop', 75000)` |
| `__len__` | `len(obj)` | `len(cart)` |
| `__add__` | `a + b` | `Salary + Salary` |
| `__eq__` | `a == b` | `user1 == user2` |

- Without `__str__`, `print(obj)` shows `<__main__.Employee object at 0x...>`.
- `__eq__` compares by value you choose (username, account number).
- **Defining `__eq__` removes the default `__hash__`**. Objects become unhashable (no sets, no dict keys) until you define `__hash__` from the same field.
- Return `NotImplemented` for unsupported types:

```python
def __eq__(self, other):
    if not isinstance(other, User):
        return NotImplemented
    return self.username == other.username
```

- `__add__` should return the same type. Add `__radd__` to make `sum(...)` work.

## 9. Dataclasses

```python
@dataclass
class Employee:
    name: str
    department: str = "Software"
    salary: int = 50000
```

- `@dataclass` writes `__init__`, `__repr__` and `__eq__` from the annotated fields.
- `print(Student("Kalid", 25, 92.5))` gives `Student(name='Kalid', age=25, marks=92.5)`.
- Fields with defaults must come after fields without defaults.
- A list needs `field(default_factory=list)`. `items: list = []` raises `ValueError`.
- Comparison by value: `Product("Laptop", 75000) == Product("Laptop", 75000)` is `True`.
- `@dataclass(order=True)` allows sorting by fields in order (first `score`, then `name`).
- A normal dataclass is not hashable. `frozen=True` makes it immutable and hashable.
- `__post_init__` can validate or compute fields.

## 10. The Employee Management System (file 10)

```
Employee (abstract)  <-- Developer, Tester, Manager
        has an Address (dataclass)
EmployeeManagementSystem: add, display_all, total, search
```

- `Employee` has `company = "AI Solutions"` (class attribute), a protected `_salary`, an abstract `calculate_bonus()`, `__str__` and `__eq__` (by `emp_id`).
- Bonus rates: Developer 20%, Tester 15%, Manager 25% → `18000.0`, `10500.0`, `30000.0`.
- Polymorphism: the same `calculate_bonus()` call on a list of different employees.
- `developer == Developer(101, ...)` is `True` because the `emp_id` is the same. Add `__hash__` to put employees in sets.
- `EmployeeManagementSystem.add_employee` does not check for a duplicate `emp_id`.

## Common Mistakes

| Mistake | Result |
|---|---|
| `def __init__(self, items=[])` | the list is shared by all objects |
| mutable class attribute `items = []` | shared by all objects |
| `__eq__` without `__hash__` | object cannot be in a set or used as a dict key |
| `__eq__` that reads `other.field` | crashes with other types |
| `withdraw(-500)` not rejected | balance goes up |
| forgetting `self` | `TypeError: takes 1 positional argument but 2 were given` |
| forgetting `super().__init__()` | parent attributes are missing |
| instantiating an abstract class | `TypeError` |

## Quick Revision

- Class attributes are shared. Instance attributes are per object.
- `self`, `cls`, or nothing: instance, class, static method.
- `super()` calls the parent. Use `isinstance` / `issubclass` for "is-a".
- Polymorphism and duck typing: same call, different behavior.
- Encapsulation: `_x` convention, `__x` mangling, `@property` for rules.
- Abstract classes cannot be instantiated.
- `__str__` for users, `__repr__` for developers, `__eq__` needs `__hash__`.
- Dataclass: `field(default_factory=...)` for lists.