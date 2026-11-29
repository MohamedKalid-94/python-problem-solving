# Practice - Python Internals

Predict the result **before** you run each snippet. Then write a function that returns the answer and add `assert` checks.

## Memory Model

1. Print `sys.getrefcount(x)` after each step: create, alias, `del` the alias. Explain why it starts at 2.
2. Create a reference cycle, delete both names, and use `gc.collect()` to free it. What does it return?
3. Compare `sys.getsizeof` of a list of 100,000 ints with a generator of the same range. Which part does `getsizeof` miss?
4. Watch a list's size while you append 1,000 items. How many different sizes appear? Why?
5. Compare the memory of a class with and without `__slots__`. What can you no longer do?
6. Use `dis.dis` on `def add(a, b): return a + b` and name each instruction.
7. Use `tracemalloc` to measure the peak memory of building a list vs a generator of 1,000,000 numbers.

## References

8. Predict: `a = [1, 2]; b = a; b.append(3); print(a)`.
9. Write `def f(items): items = items + [1]` and `def g(items): items += [1]`. Call both on a list. Which changes the caller's list? Why?
10. Write a function that tries to swap two ints. Why does the caller not see the swap? Return a tuple instead.
11. Explain `x = 10; y = x; y = 20; print(x)` without using the word "copy".
12. Create two dictionaries that alias a config and show a change through one name.

## Copy

13. List 5 ways to make a shallow copy of a list.
14. Predict the output: `a = [[1], [2]]; b = a[:]; b[0].append(9); print(a)`.
15. Copy a dictionary that has a list value with `copy()` and `deepcopy`. Change the list in the copy. Compare.
16. Write `with_item(items, item)` that returns a new list without changing the original.
17. Show that `deepcopy` keeps shared items shared (`[x, x]`). Why does that matter?
18. Deep-copy a list that contains itself. Does it loop forever?
19. Time `copy.copy` and `copy.deepcopy` on a big nested list. How much slower is deepcopy?
20. Deep-copy an object of your own class that has a list attribute.

## Mutable / Immutable

21. Show that `append` keeps the `id` and `+` on strings changes it.
22. Compare `a += [3]` and `a = a + [3]` when another name points to the same list.
23. Run `t = ([1, 2], 3); t[0].append(4)`. Why does it work? Is `hash(t)` possible?
24. Write the mutable-default-argument bug, show it, then fix it.
25. Create a 3x3 grid with `[[0] * 3] * 3`, change one cell, explain the output, and fix it.
26. Show three ways a `str` "change" creates a new object.
27. Why is `"".join(parts)` better than `s += part` in a loop for large inputs? Measure it.

## Hashing

28. Which of these are hashable and why: `10`, `"a"`, `(1, 2)`, `(1, [2])`, `[1]`, `{"a": 1}`, `frozenset({1})`?
29. Run `python -c "print(hash('abc'))"` three times. What do you see? Run it with `PYTHONHASHSEED=1`.
30. Why is `hash(prompt)` a bad cache key? Write the fix.
31. Show `hash(-1) == hash(-2)` and explain how a dictionary still keeps both keys.
32. Write a class with `__eq__` and `__hash__`. Put duplicates in a set.
33. Make `__eq__` return `NotImplemented` for other types. Why is that better than raising an error?
34. Create an object whose hash changes after it is in a set. What happens when you look it up?
35. Why must equal objects have equal hashes? What breaks if they do not?
36. Use `hashlib.sha256` to create a stable key for a file's content.

## Identity

37. Predict and check: `a = 256; b = 256; a is b` vs `int("257") is int("257")`.
38. Why does `"py" + "thon" is "python"` give a warning, and why should you never compare strings with `is`?
39. Use `sys.intern` to make two equal runtime strings the same object.
40. Write a class whose `__eq__` always returns `True`. Compare `obj == None` and `obj is None`.
41. Write `find_aliases(objects)` that returns index pairs referring to the same object.
42. When is `is` correct? List three cases.

## Namespaces

43. Predict the output of a function that prints a global variable and then assigns to it.
44. Write a function that uses a Local, an Enclosing, a Global and a Built-in name in one line.
45. Write `increase()` with `global` and then without. What error appears?
46. Write a `make_counter()` with `nonlocal`. Show two counters are independent.
47. Print `counter.__closure__[0].cell_contents`.
48. Predict `[f() for f in [lambda: i for i in range(3)]]`, then fix it.
49. What is the difference between `locals()` and `globals()` inside a function?
50. Shadow a built-in (`len = 5`) in a function and show what breaks.

## Real-World

51. Fix a cache that uses `hash(key)` as the key.
52. Fix a function that changes its input dictionary. It must return a new one.
53. Fix a pipeline whose "test" config changes the "production" config.
54. Debug a program where changing one row of a grid changes every row.
55. Measure the memory of reading a 100 MB file into a list vs iterating line by line.
56. Explain in 60 seconds how CPython frees memory.