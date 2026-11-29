# Interview Questions & Answers - Python Internals

## Beginner

### 1. What is a variable in Python?
A name that refers to an object. The object has the type and value, and the name just points to it.

### 2. What does `b = a` do for a list?
It makes `b` another name for the same list. Nothing is copied. A change through one name is visible through the other.

### 3. What is the difference between mutable and immutable objects?
Mutable objects (list, dict, set) can change in place. Immutable objects (int, str, tuple, frozenset) cannot. "Changing" an immutable creates a new object.

### 4. What is the difference between `==` and `is`?
`==` compares values. `is` checks whether both names refer to the same object. Use `is` mainly for `None`.

### 5. What does `id()` return?
The identity of an object during its lifetime. In CPython it is the memory address, so it differs between runs.

### 6. What is a shallow copy and what is a deep copy?
A shallow copy makes a new outer object that shares the inner objects. A deep copy copies everything recursively.

### 7. What is the LEGB rule?
The order Python uses to find a name: Local, Enclosing function, Global, Built-in.

## Intermediate

### 8. Does Python pass by value or by reference?
By **object reference**. The function's parameter is a new name for the caller's object. Mutating the object is visible to the caller. Rebinding the parameter is not.

### 9. What is the mutable default argument bug?
`def f(x, items=[])` creates the list once when the function is defined, so every call that uses the default shares it. Use `items=None` and create a new list inside.

### 10. Why does `[[0] * 3] * 3` behave badly?
It creates one inner list and repeats the same reference 3 times. Changing one row changes all. Use `[[0] * 3 for _ in range(3)]`.

### 11. What is the difference between `a += [3]` and `a = a + [3]` for a list?
`+=` extends the same list in place, so aliases see the change. `a + [3]` builds a new list and rebinds `a`, so aliases keep the old list.

### 12. Can an immutable object contain something that changes?
Yes. In `t = ([1, 2], 3)` the tuple cannot change, but the list inside can. Such a tuple is also not hashable.

### 13. Why must dictionary keys be hashable?
A dictionary uses `hash(key)` to find the slot and `==` to confirm the key. The hash must not change, so only immutable objects are safe as keys.

### 14. What is a hash collision and how does a dictionary handle it?
Two different keys have the same hash (for example `hash(-1) == hash(-2)` in CPython). The dictionary compares the keys with `==` to tell them apart.

### 15. What are the rules for `__eq__` and `__hash__`?
Equal objects must have equal hashes, and the hash must be calculated from the same immutable data used by `__eq__`. Return `NotImplemented` from `__eq__` for unsupported types.

### 16. Why is `hash("text")` a bad cache key?
String hashes are randomized for each process (`PYTHONHASHSEED`), so they change between runs, and two different strings can collide. Use the string itself, or `hashlib.sha256` for a stable digest.

### 17. What do `global` and `nonlocal` do?
`global` lets a function rebind a module-level name. `nonlocal` lets an inner function rebind a variable of the enclosing function. Reading a variable needs neither.

### 18. What is `UnboundLocalError`?
Assigning to a name anywhere in a function makes it local for the whole function. Reading it before the assignment raises `UnboundLocalError`, even if a global with the same name exists.

## Advanced

### 19. How does CPython manage memory?
Reference counting frees an object as soon as its count reaches 0. A cyclic garbage collector (`gc`) finds and frees groups of objects that only refer to each other. Small objects use a private allocator for speed.

### 20. What is a reference cycle and why does reference counting miss it?
Objects that refer to each other (`a.append(b); b.append(a)`). After deleting both names the counts are still above 0, so only the cycle collector can free them.

### 21. Why does `sys.getrefcount(x)` return one more than expected?
Passing `x` to the function creates a temporary extra reference.

### 22. Why is `sys.getsizeof` misleading?
It is shallow. For a list it reports only the list's own memory, not the objects inside. Use `tracemalloc` or add up the contents to measure the real cost.

### 23. Why is `list.append` O(1) on average?
A list over-allocates its memory, so most appends use free space. It resizes only now and then, which is amortized O(1).

### 24. What does `__slots__` do?
It replaces the per-instance `__dict__` with fixed slots. Objects use less memory and attribute access is slightly faster, but you cannot add new attributes.

### 25. Why does `int("256") is int("256")` print `True` and `int("257") is int("257")` print `False`?
CPython keeps one cached object for each int from -5 to 256. It is an implementation detail. Never use `is` to compare numbers or strings.

### 26. What is string interning?
Python can reuse one string object for equal strings (identifier-like literals). `sys.intern(s)` forces it. It saves memory and speeds up comparisons.

### 27. Why is `x is None` safer than `x == None`?
A class can define `__eq__` to return `True` for everything, so `== None` can lie. `is` compares identity and cannot be overridden.

### 28. What is a closure?
An inner function that keeps access to variables of its enclosing function even after that function has returned. The variables live in cells (`func.__closure__`).

### 29. What is the late-binding closure gotcha?
`[lambda: i for i in range(3)]` creates three functions that all look up `i` when called, so all return 2. Fix it with a default argument: `lambda i=i: i`.

### 30. Why is a deep copy more expensive?
It visits and copies every nested object and keeps a memo of what it copied to handle shared items and cycles. That takes more time and memory than copying only the outer container.

### 31. What happens if an object's hash changes while it is in a set?
The set looks in the wrong slot, so the object seems to be missing (`obj in s` is `False`) even though it is still stored. Hashes must come from immutable data.

### 32. What is `dis` useful for?
It shows the bytecode CPython runs for a function. It helps you understand costs, such as why `a + b` becomes a `BINARY_OP` instruction.

### 33. How do you find unexpected shared changes in a program?
Compare identities with `is` or `id()` to see which names point to the same object, then copy at the boundary (`copy.deepcopy` or `[*items]`) so functions do not mutate their inputs.

## Practical Tasks

1. Predict the output of code that shares a list between a function and its caller.
2. Show the mutable default bug and fix it.
3. Show a shallow copy leaking a nested change, and fix it with `deepcopy`.
4. Write a class with correct `__eq__` and `__hash__`, and put duplicates in a set.
5. Explain why `hash(prompt)` is a bad cache key and write the fix.
6. Fix `[[0] * 3] * 3`.
7. Predict `[f() for f in [lambda: i for i in range(3)]]` and fix it.
8. Measure the memory of a list vs a generator with `tracemalloc`.