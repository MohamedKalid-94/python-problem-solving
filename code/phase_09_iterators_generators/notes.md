# Notes - Iterators and Generators

## 1. Iterable vs Iterator

| | Iterable | Iterator |
|---|---|---|
| Has | `__iter__()` | `__next__()` and `__iter__()` (returns itself) |
| Examples | list, str, tuple, dict, range | `iter(list)`, files, generators |
| Reusable? | yes (`iter()` gives a fresh iterator) | no, used up after one pass |

```python
numbers = [10, 20, 30]        # iterable
iterator = iter(numbers)      # iterator
next(iterator)                # 10
next(iterator)                # 20
next(iterator)                # 30
next(iterator)                # StopIteration
```

- `iter(obj)` returns an iterator. `next(it)` returns the next value.
- When the data ends, `next()` raises **`StopIteration`**. A `for` loop catches it for you.
- `iter("Python")` walks the characters one by one. Calling `next` five times gives `P y t h o`.

### What a `for` loop really does

```python
iterator = iter(items)
while True:
    try:
        item = next(iterator)
    except StopIteration:
        break
    ...
```

This is the same as the manual iteration example (`try: while True: next(iterator) ... except StopIteration`).

## 2. Custom Iterator (`Count`, `EmployeeIterator`)

```python
class Count:
    def __init__(self, maximum):
        self.maximum = maximum
        self.current = 1

    def __iter__(self):
        return self                       # an iterator returns itself

    def __next__(self):
        if self.current <= self.maximum:
            value = self.current
            self.current += 1
            return value
        raise StopIteration               # tells the loop to stop
```

- `__iter__` returns the iterator. `__next__` returns the next value or raises `StopIteration`.
- The object **remembers its position** (`current` / `index`).
- Because it returns `self`, it is **single-pass**:

```python
counter = Count(3)
list(counter)     # [1, 2, 3]
list(counter)     # []   <- used up
```

- To loop many times, return a **new** iterator from `__iter__` (a generator method is the simplest way).

## 3. Generators and `yield`

```python
def simple_generator():
    yield 1
    yield 2
    yield 3
```

- A function with `yield` is a **generator function**. Calling it does **not** run the body. It returns a generator object (`<generator object ...>`).
- Every `next()` runs the body until the next `yield`, **pauses** there and keeps all local variables.
- When the function ends, `StopIteration` is raised.
- A generator is an iterator: it can be used **once**.

### `yield` vs `return`

| | `return` | `yield` |
|---|---|---|
| Result | one value, function ends | one value at a time, function pauses |
| `return_example()` | `[1, 2, 3]` (a full list) | `yield_example()` gives a generator |
| Memory | whole result in memory | one value in memory |

### Multiple `yield` (shows the order)

```python
def multiple_yield_generator():
    print("First value generated")
    yield 10
    print("Second value generated")
    yield 20
```

Each message prints only when the next value is requested. This proves the code runs **lazily**.

### Generator state and `send()`

```python
def state_generator():
    print("Start")
    value = yield 100          # pause here; value comes from send()
    print("Received:", value)
    yield 200
```

```python
generator = state_generator()
next(generator)                # prints "Start", gives 100
generator.send("Python")       # prints "Received: Python", gives 200
next(generator)                # StopIteration
```

- `send(value)` resumes the generator and makes the `yield` expression return `value`.
- Call `next()` first ("prime" it). `send("x")` on a brand new generator raises `TypeError`.

### Infinite generator

```python
def infinite_counter():
    number = 1
    while True:
        yield number
        number += 1
```

Safe because values are made on demand. Never call `list()` on it. Use `next()` in a loop or `itertools.islice`.

### Filtering generator

```python
def even_numbers(numbers):
    for number in numbers:
        if number % 2 == 0:
            yield number
```

## 4. Generator Expressions

```python
[number * 2 for number in range(5)]     # list: [0, 2, 4, 6, 8], built now
(number * 2 for number in range(5))     # generator: one value at a time
```

- Same syntax as a list comprehension, but with `( )`.
- Lazy and single-use. `print(gen)` shows `<generator object ...>`, not the values.
- Conditions: `(n for n in range(1, 11) if n % 2 == 0)`. Several: `if n % 2 == 0 and n % 3 == 0` (gives 6, 12, 18 for 1..19).
- `calculate_prices` returns a generator: `(price * 1.18 for price in prices)` gives `118.0, 236.0, 354.0`.
- Use a list when you need `len()`, indexing, or to loop more than once.

### Memory efficiency

```python
list_values = [n for n in range(100000)]       # stores 100,000 numbers
generator_values = (n for n in range(100000))  # stores only its state
```

A generator object stays small (about 200 bytes) no matter how many values it can produce. You can check with:

```python
import sys
sys.getsizeof(list_values)         # large
sys.getsizeof(generator_values)    # small
```

## 5. Lazy Evaluation

- **Eager:** compute everything now (`[n * 2 for n in range(5)]`).
- **Lazy:** compute one value only when it is needed (`lazy_numbers` prints `Generating: 0` just before giving the first value).

### Generator pipeline

```python
numbers = read_numbers()             # 1..10
evens = filter_even(numbers)         # 2, 4, 6, 8, 10
squares = square_numbers(evens)      # 4, 16, 36, 64, 100
for value in squares:
    print(value)
```

- Each value flows through **all** steps before the next value is read.
- No step builds a full list, so memory stays small.
- Nothing runs until the `for` loop asks for values.

### Where laziness helps

| Case | Example in the files |
|---|---|
| Infinite data | `infinite_numbers`, `sensor_data_stream` |
| Large files | `read_large_file` (a real file would use `with open`) |
| API pagination | `fetch_pages`: page 3-5 are never fetched if you stop after 2 |
| Huge datasets | `dataset_generator(1000000)` gives 3 values without building 1,000,000 |
| RAG chunking | `document_chunk_generator` yields 3-word chunks one at a time |

## 6. Real-World Patterns (file 05)

| Function | What it does |
|---|---|
| `EmployeeIterator` | custom iterator over a list of employees |
| `log_reader(logs)` | yields log lines one by one |
| `even_number_generator` | filters even numbers |
| generator expression | high-value transactions (`amount > 1000`) |
| `dataset_generator(size)` | yields `1..size` lazily |
| `api_page_generator(total_pages)` | simulates fetching API pages on demand |
| `document_chunk_generator(documents, chunk_size)` | splits documents into word chunks for RAG |
| `batch_generator(data, batch_size)` | yields batches `data[i:i + batch_size]` |
| `sensor_data_stream()` | infinite stream of readings |
| `ai_dataset_loader(dataset)` | yields `{"input": item, "processed": item.upper()}` |

### Chunking example

```python
words = "Python is widely used in artificial intelligence applications".split()
# chunk_size 3 -> [['Python', 'is', 'widely'], ['used', 'in', 'artificial'], ['intelligence', 'applications']]
```

## 7. Common Mistakes

| Mistake | What happens |
|---|---|
| looping a generator or custom iterator twice | the second loop is empty |
| `__iter__` returning `self` in a collection class | the collection works only once |
| `send("x")` before `next()` | `TypeError` |
| `list(infinite_generator)` | never ends, uses all memory |
| `batch_generator(generator, n)` | `TypeError: object of type 'generator' has no len()` |
| expecting `print(gen)` to show values | it shows `<generator object ...>` |
| forgetting `StopIteration` in a custom `__next__` | an endless loop |

### Making `batch_generator` work for any iterable

```python
from itertools import islice

def batched(iterable, size):
    iterator = iter(iterable)
    while batch := list(islice(iterator, size)):
        yield batch
```

### Reading a real large file

```python
def read_lines(path):
    with open(path, encoding="utf-8") as file:
        for line in file:
            yield line.rstrip("\n")
```

## Quick Revision

- Iterable → `iter()` → iterator → `next()` → `StopIteration`.
- `__iter__` returns the iterator, `__next__` returns the next value or raises `StopIteration`.
- `yield` pauses the function and keeps its state. Calling a generator function runs nothing yet.
- `( )` is lazy, `[ ]` is eager.
- Generators and iterators are used up after one pass.
- Lazy pipelines process one item at a time and use constant memory.