# Interview Questions & Answers - Object-Oriented Programming

## Beginner

### 1. What is a class and what is an object?
A class is a blueprint that defines attributes and methods. An object (instance) is one thing created from it, such as `Student("Kalid", 25)`.

### 2. What is `self`?
The first parameter of an instance method. It refers to the object the method is called on. `student.display()` is the same as `Student.display(student)`.

### 3. What does `__init__` do?
It runs when an object is created and sets up its attributes. It returns `None`.

### 4. What is the difference between a class attribute and an instance attribute?
A class attribute (`school_name`) is shared by all objects. An instance attribute (`self.name`) belongs to one object.

### 5. What is the difference between instance, class and static methods?
An instance method gets `self` and works with one object. A class method (`@classmethod`) gets `cls` and works with the class. A static method (`@staticmethod`) gets neither and is a helper inside the class.

### 6. What are the four pillars of OOP?
Encapsulation, abstraction, inheritance and polymorphism.

### 7. What is inheritance?
A child class gets the attributes and methods of a parent class and can add or change them. Example: `Dog(Animal)`.

## Intermediate

### 8. What is method overriding?
A child class defines a method with the same name as the parent's, so the child's version is used. Example: `Manager.work` replaces `Employee.work`.

### 9. What does `super()` do?
It gives access to the parent class. `super().__init__(name)` runs the parent's constructor, and `super().display()` runs the parent's `display` before adding more.

### 10. What are single, multilevel and multiple inheritance?
Single: one parent (`Dog(Animal)`). Multilevel: a chain (`Vehicle` → `Car` → `SportsCar`). Multiple: several parents (`Smartphone(Camera, MusicPlayer)`).

### 11. What is the MRO?
The method resolution order: the order in which Python searches classes for a method. See it with `Class.__mro__`. In multiple inheritance Python searches the parents from left to right.

### 12. What is polymorphism?
The same call works on different objects, each behaving in its own way: `animal.sound()` for `Dog` and `Cat`, or `process_payment(method, amount)` with any payment class.

### 13. What is duck typing?
If an object has the method you call, it works, whatever its class. `Bird` and `Fish` both have `move()` and need no common parent.

### 14. What is encapsulation and how does Python do it?
Keeping data safe behind rules. Python uses conventions: `name` public, `_name` internal ("protected"), `__name` name-mangled ("private"). `@property` adds validation.

### 15. Is `__balance` really private?
No. Python renames it to `_BankAccount__balance`, so `account._BankAccount__balance` still works. It prevents accidents, not access.

### 16. What is an abstract class?
A class that cannot be instantiated and declares methods that children must implement (`ABC` with `@abstractmethod`). `Shape()` raises `TypeError`.

### 17. What do `__str__` and `__repr__` do?
`__str__` gives readable text for users (`print(obj)`). `__repr__` gives an unambiguous text for developers, ideally code that recreates the object (`Product('Laptop', 75000)`).

## Advanced

### 18. What is the problem with a mutable default argument in a constructor?
`def __init__(self, items=[])` creates the default list once, so all objects share it. Use `items=None` and create a new list inside.

### 19. What is the trap of a mutable class attribute?
`items = []` at class level is shared by every object. Create mutable data in `__init__` with `self.items = []`.

### 20. Why does defining `__eq__` make an object unhashable?
When you define `__eq__` without `__hash__`, Python sets `__hash__` to `None`, because equal objects must have equal hashes. You then cannot use the object in a set or as a dict key until you define `__hash__` from the same field (for example `emp_id`).

### 21. What should `__eq__` do when `other` is a different type?
Return `NotImplemented`. Accessing `other.username` on an int raises `AttributeError`.

### 22. How would you make `sum()` work on your own class?
Implement `__add__` and `__radd__`. `sum()` starts from `0`, so it evaluates `0 + obj`, which calls `obj.__radd__(0)`.

### 23. Why is `ATMAccount.withdraw(-500)` dangerous?
`-500 <= balance` is true, so `balance -= -500` increases the balance. Always reject amounts `<= 0` and raise an error for invalid input instead of ignoring it.

### 24. What is the Pythonic alternative to getters and setters?
`@property` with an optional `@name.setter`. Callers use plain attribute syntax (`product.price = 80000`) while your code validates the value.

### 25. What is a dataclass?
A decorator that generates `__init__`, `__repr__` and `__eq__` from annotated fields. Use `field(default_factory=list)` for mutable defaults, `order=True` for sorting, `frozen=True` for immutable and hashable objects.

### 26. Why can't a dataclass field be `items: list = []`?
A mutable default would be shared by all instances. Dataclasses raise `ValueError` and require `field(default_factory=list)`.

### 27. When would you use composition instead of inheritance?
For a "has-a" relation. An `Employee` has an `Address` (the dataclass in file 10). Composition is more flexible and avoids deep class hierarchies.

### 28. What is the diamond problem?
Two parents inherit from the same base class, and a child inherits from both. Python solves it with a linear MRO (C3), and cooperative `super()` calls run each class once.

### 29. Why should methods return values instead of printing?
Returned values can be tested, reused and combined. A method that only prints (like `calculate_interest` and `area` in the examples) cannot be used in another calculation or checked with `assert`.

### 30. How would you improve the `EmployeeManagementSystem` class?
Reject duplicate `emp_id`s, store employees in a dictionary by ID, return results from `search_employee`, add `remove_employee`, and validate salaries.

## Practical Tasks

1. Build a `BankAccount` class that rejects negative amounts and overdrafts.
2. Show the mutable default argument bug and fix it.
3. Write `Circle`, `Rectangle` and `Triangle` classes whose `area()` returns real values, and a function that totals them.
4. Make a class usable in a set (`__eq__` and `__hash__`).
5. Make `sum([Salary(1), Salary(2)])` work.
6. Turn a plain class into a dataclass and sort a list of them.
7. Draw the MRO of `Smartphone(Camera, MusicPlayer)` and explain it.
8. Convert a `get_price` / `set_price` pair into `@property`.