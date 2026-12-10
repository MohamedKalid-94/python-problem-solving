# Interview Questions & Answers - Variables & Memory Model

## Beginner

### 1. What is a variable in Python?
A name that refers to an object in memory. It does not store the value itself.

### 2. What happens when you run `a = 10`?
Python creates (or reuses) an `int` object with value 10 and binds the name `a` to it.

### 3. What is dynamic typing?
Types belong to objects, not names. A name can be rebound to an object of any type, and types are checked at run time.

### 4. What are mutable and immutable objects?
Mutable objects can change in place (list, dict, set). Immutable objects cannot (int, float, bool, str, tuple). "Changing" an immutable object creates a new one.

### 5. What does `input()` return?
Always a string. Convert it with `int()` or `float()` before arithmetic.

### 6. How do you swap two variables?
`a, b = b, a`. Python builds a temporary tuple, so no extra variable is needed.

### 7. What does `id()` return?
The identity of an object during its lifetime. In CPython it is the memory address and it differs between runs.

## Intermediate

### 8. What is the difference between assignment and copy?
`a = b` makes both names refer to the same object. `a = b.copy()` creates a new object.

### 9. What is the difference between mutation and rebinding?
Mutation changes the object itself (`lst.append(1)`) and every name sees it. Rebinding makes a name refer to a different object (`lst = [9]`) and other names are unaffected.

### 10. What is the difference between `==` and `is`?
`==` compares values. `is` asks whether two names refer to the same object. `[1, 2] == [1, 2]` is `True`, but `[1, 2] is [1, 2]` is `False`.

### 11. When should you use `is`?
Almost only for `None`: `if x is None`. Never compare numbers or strings with `is`.

### 12. Why can a tuple change even though it is immutable?
A tuple cannot change **which objects it holds**, but a mutable object inside it can change: `t = ([1, 2], 3); t[0].append(3)` works. Such a tuple is not hashable.

### 13. What is a shallow copy and what is a deep copy?
A shallow copy (`.copy()`, `[:]`, `list(a)`) makes a new outer list but shares the inner objects. A deep copy (`copy.deepcopy`) copies everything.

### 14. What happens when you try to change a character of a string?
`name[0] = "J"` raises `TypeError` because strings are immutable. `name = "J" + name[1:]` creates a new string.

### 15. What happens when `int("10.5")` runs?
`ValueError`. Use `int(float("10.5"))` to convert a decimal string to an integer.

### 16. What does `del` do?
It removes a name (and lowers the object's reference count). The object is freed only when no references remain.

## Advanced

### 17. How does Python manage memory?
CPython uses a private heap. Objects are freed by reference counting, and a cycle collector (`gc`) frees groups of objects that refer only to each other.

### 18. Why does `sys.getrefcount(x)` return one more than expected?
Passing `x` to the function creates a temporary extra reference.

### 19. What is a reference cycle, and why does reference counting miss it?
Objects that refer to each other (`a = []; b = [a]; a.append(b)`). After deleting both names the counts stay above 0, so only the cycle collector can free them.

### 20. Why does `gc.collect()` often return 0?
It returns the number of unreachable objects it found. If your program has no cycles, there is nothing to collect.

### 21. Why can `a = 256; b = 256; a is b` be `True` but `257` be `False`?
CPython caches the ints from -5 to 256. This is an implementation detail and must not be relied on.

### 22. Why does changing one list reference affect another?
Both names refer to the same list object, so mutating it is visible through either name.

### 23. Why does changing an integer variable not affect another variable?
`b = 200` rebinds `b` to a different object. The original int is never modified, and ints are immutable.

### 24. Why are strings immutable?
They are hashable (so they can be dictionary keys), safe to share between names and threads, and can be reused by Python to save memory.

### 25. How can you prove that `name = name + "x"` does not change a string?
Print `id(name)` before and after: it is different. And `name[0] = "J"` raises `TypeError`.

## Practical Tasks

1. Predict the output of code that shares a list between two names.
2. Explain why `list_1 == list_2` and `list_1 is list_2` differ.
3. Show list copy vs assignment with `id()`.
4. Identify the mutable and immutable objects in a snippet.
5. Create a reference cycle and free it with `gc.collect()`.
6. Make the tuple example print the `TypeError` message safely.