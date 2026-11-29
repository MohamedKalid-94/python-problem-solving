# Interview Questions & Answers - Variables & Memory Model

## Beginner

### 1. What is a variable in Python?
A variable is a name that refers to an object in memory. It does not store the value itself.

### 2. Does Python store values inside variables?
No. A variable holds a reference to an object. Several names can refer to the same object.

### 3. What happens when you run `a = 10`?
Python creates (or reuses) an `int` object with value 10 and binds the name `a` to it.

### 4. What is dynamic typing?
Types belong to objects, not names. A name can be rebound to an object of any type, and types are checked at runtime.

```python
x = 10
x = "Python"
```

### 5. What are mutable objects?
Objects that can be changed in place after creation: list, dict, set.

### 6. What are immutable objects?
Objects that cannot be changed after creation: int, float, bool, str, tuple.

### 7. What does `input()` return?
Always a `str`. Convert it with `int()` or `float()` before arithmetic.

## Intermediate

### 8. What is the difference between assignment and copy?
`a = b` makes both names refer to the same object. `a = b.copy()` creates a new object.

### 9. What is the difference between mutation and rebinding?
Mutation changes the object itself (`lst.append(1)`), visible through every name. Rebinding makes a name refer to a different object (`lst = [9]`) and leaves other names alone.

### 10. What is the difference between `==` and `is`?
`==` compares values. `is` checks whether two names refer to the same object.

```python
[1, 2] == [1, 2]   # True
[1, 2] is [1, 2]   # False
```

### 11. When should you use `is`?
Almost only for `None`: `if x is None`. Never use `is` to compare numbers or strings.

### 12. What does `id()` return?
A unique identity for an object during its lifetime. In CPython it is the memory address. It differs between runs.

### 13. Why are strings immutable?
- They are hashable, so they can be dict keys and set members.
- They are safe to share between names and threads.
- Python can intern and reuse them to save memory.

### 14. What is the difference between shallow and deep copy?
A shallow copy creates a new outer object but shares the nested objects. A deep copy (`copy.deepcopy`) recursively copies everything.

### 15. Explain Python memory management.
CPython uses a private heap managed automatically. Objects are freed by reference counting, and a cyclic garbage collector cleans up reference cycles.

### 16. What does `del` do?
It removes a name (and decrements the object's reference count). The object is freed only when no references remain.

## Advanced

### 17. Why does changing one list reference affect another?
Both names refer to the same list object, so mutating it is visible through either name.

### 18. Why does changing an integer variable not affect another variable?
`b = 200` rebinds the name `b` to a different object. The original int is never modified, and ints are immutable.

### 19. How does garbage collection work in CPython?
Each object has a reference count. When it reaches 0 the object is freed immediately. Because objects in a cycle never reach 0, the `gc` module periodically finds and frees unreachable cycles.

### 20. What is a reference cycle?
Objects that refer to each other, such as `a = []; b = [a]; a.append(b)`. After deleting both names the counts stay above 0, so only the cyclic GC can free them.

### 21. Why does `sys.getrefcount(x)` return one more than expected?
Passing `x` as an argument creates a temporary extra reference.

### 22. Why can `a = 256; b = 256; a is b` be `True` but `257` be `False`?
CPython caches small integers (-5 to 256). This is an implementation detail and must never be relied on.

### 23. Can an immutable object contain something that changes?
Yes. In `t = ([1, 2], 3)` the tuple cannot be changed, but the inner list can be mutated. The tuple still refers to the same list.

### 24. What is the difference between `+=` on a list and on a tuple?
On a list, `+=` mutates the existing object. On a tuple, it creates a new tuple and rebinds the name.

### 25. What happens when a function modifies a list argument?
The parameter name refers to the caller's list, so mutating it affects the caller. Rebinding the parameter inside the function does not.

## Practical Tasks

1. Predict the output of code that shares a list between names.
2. Explain why `list_1 == list_2` and `list_1 is list_2` differ.
3. Show list copy vs assignment using `id()`.
4. Identify mutable and immutable objects in a code snippet.
5. Create a reference cycle and free it with `gc.collect()`.
6. Debug a bug caused by a shared mutable default or shared reference.