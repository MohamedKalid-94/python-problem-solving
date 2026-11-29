# Interview Questions & Answers - Iterators and Generators

## Beginner

### 1. What is an iterable and what is an iterator?
An iterable is an object you can loop over (list, str, dict, range). It has `__iter__()`. An iterator produces its next value on each `next()` call and raises `StopIteration` at the end. It has `__next__()` and `__iter__()`.

### 2. What does `iter()` do?
It returns an iterator for an iterable: `iter([10, 20, 30])`.

### 3. What does `next()` do?
It returns the next value of an iterator. When the values are finished it raises `StopIteration`.

### 4. What is `StopIteration`?
The exception that signals "no more values". A `for` loop catches it automatically and ends. In manual code you catch it with `try / except StopIteration`.

### 5. What does a `for` loop do internally?
It calls `iter()` on the object, then calls `next()` repeatedly until `StopIteration`.

### 6. What is a generator?
An iterator made by a function that contains `yield`, or by a generator expression. It produces values one at a time and remembers where it stopped.

### 7. What is the difference between `return` and `yield`?
`return` ends the function and gives one result (for example a whole list). `yield` gives one value and **pauses** the function, so it can give many values over time.

## Intermediate

### 8. How do you write a custom iterator?
Create a class with `__iter__()` returning `self` and `__next__()` that returns the next value or raises `StopIteration`. Keep the position in an attribute (`self.current` or `self.index`), like `Count` and `EmployeeIterator`.

### 9. What happens when you call a generator function?
The body does not run. You get a generator object. The body starts running at the first `next()` and stops at each `yield`.

### 10. What does the "multiple yield" example show?
The print statements between the `yield`s appear only when the next value is requested (`First value generated`, then `Second value generated`, ...). It proves that the function runs lazily and pauses between values.

### 11. How does `send()` work (generator state)?
`generator.send(value)` resumes a paused generator and makes the `yield` expression return `value`. In `state_generator`, `value = yield 100` receives `"Python"` and prints `Received: Python`. You must call `next()` first to reach the first `yield`, otherwise `send("x")` raises `TypeError`.

### 12. Why is an infinite generator safe?
It makes each value only when asked, so it never builds the whole sequence. Do not call `list()` on it. Take what you need with `next()` in a loop, `islice` or `takewhile`.

### 13. What is a generator expression and how is it different from a list comprehension?
It uses parentheses: `(n * 2 for n in range(5))`. A list comprehension builds the full list now. A generator expression creates a lazy generator that gives one value at a time and uses almost no memory.

### 14. Why does `print(generator_expression)` not show the values?
Because the values do not exist yet. It prints `<generator object <genexpr> at 0x...>`. The values are created when you iterate.

### 15. Why does looping over a generator twice give nothing the second time?
A generator is an iterator, and an iterator is used up after one pass. Create a new generator or keep the results in a list.

### 16. What is lazy evaluation?
Computing a value only when it is needed. Eager evaluation computes everything immediately. In `lazy_numbers`, the message `Generating: 0` appears just before the first value is produced, not when the generator is created.

### 17. How does a generator pipeline work?
Each generator takes values from the previous one. In `read_numbers → filter_even → square_numbers`, one number flows through all three steps before the next is read, so no step builds a full list.

## Advanced

### 18. Why does a second loop over `EmployeeIterator` give no results?
Its `__iter__` returns `self`, and `self.index` is already at the end after the first loop. To make a collection loopable many times, make `__iter__` return a **new** iterator each time, for example with `yield` inside `__iter__`.

### 19. How would you process a very large file?
Open it with `with open(path) as file:` and `yield` lines inside a generator. Only one line is in memory at a time and the file closes when the generator finishes. `read_large_file` in the examples uses a list to keep the output simple, but the pattern is the same.

### 20. Why does `batch_generator(data, batch_size)` fail with a generator as input?
It uses `len(data)` and slicing (`data[index:index + batch_size]`), which exist only for sequences like lists. A generator has no length: `TypeError: object of type 'generator' has no len()`. Use `itertools.islice` to batch any iterable:

```python
def batched(iterable, size):
    iterator = iter(iterable)
    while batch := list(islice(iterator, size)):
        yield batch
```

### 21. How do generators help with API pagination?
`api_page_generator` fetches a page only when the next value is requested. If you stop after page 2, pages 3 and later are never requested, so no extra API calls or memory are used.

### 22. How do generators help with RAG document chunking?
`document_chunk_generator` splits each document into word chunks and yields them one at a time, so you can embed and store each chunk without holding all chunks of all documents in memory.

### 23. How much memory does a generator use compared with a list?
A generator object has a small constant size (about 200 bytes) whatever number of values it can produce. A list stores all its values. You can measure this with `sys.getsizeof` and `tracemalloc`.

### 24. What are the limits of generators?
They are single-pass, have no `len()` and no indexing, and are harder to debug. If you need the data more than once, store it in a list or create the generator again.

### 25. What does `yield from` do?
It hands over to another iterable and yields all its values, so `yield from other` replaces a `for item in other: yield item` loop. It is also the clean way to flatten nested data.

### 26. What do `close()` and `throw()` do on a generator?
`close()` stops the generator and runs its `finally` block. `throw(error)` raises an exception inside the generator at the point where it is paused.

### 27. What is the value of `return` inside a generator?
It ends the generator, and the returned value is stored in `StopIteration.value`.

### 28. Why use floats carefully in `calculate_prices`?
`price * 1.18` uses floats, which cannot represent every decimal exactly. For learning it is fine (`118.0, 236.0, 354.0`). For real money use `decimal.Decimal` or whole units like paise.

### 29. When would you choose a list over a generator?
When you need the data more than once, need `len()` or indexing, or the data is small. Choose a generator for large, streamed or infinite data and for pipelines.

### 30. Why can an iterator and a generator both be used in a `for` loop?
Both are iterators: they have `__iter__` (returning `self`) and `__next__`. A generator is simply an iterator that Python builds for you from a function with `yield`.

## Practical Tasks

1. Write a custom iterator class `Count` and loop over it. Then show that a second loop is empty.
2. Make a collection class that can be looped many times.
3. Write a generator with several `yield` statements and prints, and explain the order of the output.
4. Use `send()` to pass a value into a generator.
5. Convert a list comprehension that uses lots of memory into a generator expression.
6. Build the pipeline `read_numbers → filter_even → square_numbers` and explain how one value flows through it.
7. Write a generator that fetches pages from an API one at a time.
8. Fix `batch_generator` so that it works with generators too.