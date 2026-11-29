# Practice - Object-Oriented Programming

Run each file first. Then solve these. Where possible write methods that **return** values and raise errors for bad input.

## 01 Classes and Objects

1. Create a `Book` class with `title` and `author`. Create two books and print them.
2. Add a class attribute `library_name`. Show that every book sees a change to it.
3. Set `library_name` on one object only. What happens to the others?
4. Add a method `describe()` that returns a sentence about the book.
5. Write a class with `items = []` as a class attribute. Create two objects, add to one, and print the other. Fix it.

## 02 Methods

6. Add `is_pass()` to `Student` so that it **returns** `True` or `False`, and add a pass mark parameter.
7. Write a class method `Company.rename(new_name)`.
8. Write a static method `Calculator.power(a, b)` and `Calculator.average(numbers)`.
9. Make `BankAccount.withdraw` reject negative amounts and amounts above the balance (raise `ValueError`).
10. Add `transfer(other_account, amount)` to `BankAccount`.
11. Extend `ShoppingCart` with `total(prices)` and make `remove_item` return `True` or `False`.
12. Call `student.display()` and `Student.display(student)`. Explain why both work.

## 03 Constructors

13. Write a `Rectangle(width, height)` constructor that rejects negative sizes.
14. Create `Product("Mouse")` and show the default price.
15. Write a constructor with a mutable default (`items=[]`), show the bug, and fix it.
16. Make a constructor copy the list it receives so the caller's list is not changed.
17. Add a class method `User.from_dict(data)`.
18. Create 3 cars in a loop and store them in a list.

## 04 Inheritance

19. Build `Animal` → `Dog` → `Puppy` and call a method from each level.
20. Override `work()` in `Manager` and call the parent version with `super().work()`.
21. Add `Developer.display()` that uses `super().display()` and adds the language.
22. Create `Smartphone(Camera, MusicPlayer)` and print `Smartphone.__mro__`.
23. Make a diamond (`A`, `B(A)`, `C(A)`, `D(B, C)`) and predict the order of `super()` calls.
24. Check `isinstance(sports_car, Vehicle)` and `issubclass(SportsCar, Car)`.
25. Add `CheckingAccount(Account)` with an overdraft limit.
26. Give an example where composition is better than inheritance.

## 05 Polymorphism

27. Give `Circle`, `Rectangle` and `Triangle` dimensions and make `area()` **return** the real value. Write `total_area(shapes)`.
28. Add `Square` without changing `total_area`.
29. Write two classes without a common parent that both work with `show_movement(animal)`.
30. Add a `CryptoPayment` to the payment system. Which code do you have to change?
31. What happens if you pass an object without a `pay` method to `process_payment`? Handle it.
32. Name three built-in operations that are polymorphic.

## 06 Encapsulation

33. Change `marks` of a `Student` to an invalid value (`-5`). Why is that possible? How would you prevent it?
34. Access `account.__balance`. What error? Then access `_BankAccount__balance`. What does this teach about "private"?
35. Rewrite `get_price` / `set_price` with `@property`.
36. Make a read-only `balance` property.
37. Validate the username in a property setter (at least 4 characters, no spaces).
38. Make `ATMAccount.deposit` raise an error for amounts `<= 0` instead of ignoring them.
39. Add a computed property `Circle.diameter`.

## 07 Abstraction

40. Create the abstract `Shape` and try `Shape()`. Write the error message.
41. Create a child that forgets `area()`. What error do you get when you instantiate it?
42. Use `math.pi` for `Circle.area()` and **return** the value. What is the result for radius 5?
43. Add a `Square` and a `Triangle` implementation.
44. Add `LogNotification` to the notification system.
45. When would you choose an abstract class instead of duck typing?

## 08 Magic Methods

46. Print an object without `__str__`. What do you see? Add `__str__` and compare.
47. Write `__repr__` so that `eval(repr(obj))` could recreate the object.
48. Add `__len__` and `__iter__` to `ShoppingCart` and loop over a cart.
49. Make `Salary + Salary` work and `Salary + 5` raise a clean `TypeError`. Add `__radd__` so `sum([...])` works.
50. Compare `User("a") == 5`. Fix it with `NotImplemented`.
51. Put a `User` in a set. What error do you get? Add `__hash__`.
52. Add `__lt__` and sort a list of `Salary` objects.
53. Change `BankAccount.__add__` to return a number (the combined balance) instead of a fake account.

## 09 Dataclasses

54. Convert `Product` (with `__init__`, `__repr__`, `__eq__`) into a dataclass.
55. Add a list field with `field(default_factory=list)`. What error do you get with `items: list = []`?
56. Sort players with `order=True`. In what order are the fields compared?
57. Make a `frozen=True` dataclass and try to change a field.
58. Use `__post_init__` to reject a negative price.
59. Use `dataclasses.asdict` and `dataclasses.replace` on a `User`.

## 10 Real-World

60. Add `give_raise(percent)` to `Employee` with validation.
61. Make `add_employee` reject a duplicate `emp_id`.
62. Add `remove_employee(emp_id)` and `highest_paid()` to `EmployeeManagementSystem`.
63. Add a `Contractor` role with a different bonus rule.
64. Make `search_employee` return the employee (or `None`) instead of printing.
65. Add `__hash__` to `Employee` and put employees in a set.
66. Build a `Library` system: `Book`, `Member`, `Library` with borrow and return rules.
67. Rewrite one of your phase 14 projects using classes.