# Phase 9 - Iterators and Generators

## Overview

Iterators and generators let Python process data **one item at a time** instead of building a whole list in memory. A `for` loop, a file, a stream and a pipeline all work this way. This phase explains the iterator protocol, the `yield` keyword, generator expressions and lazy evaluation, with small real-world examples (log files, API pages, document chunks, sensor streams).

## What You Will Learn

- Iterable vs iterator, `iter()`, `next()` and `StopIteration`
- How to write a custom iterator with `__iter__()` and `__next__()`
- Generator functions and `yield`, `yield` vs `return`, and generator state (`send`)
- Infinite generators
- Generator expressions and how they differ from list comprehensions
- Lazy evaluation, pipelines and why it saves memory
- Real-world patterns: log reader, pagination, RAG document chunking, batch processing, sensor stream, AI dataset loader

## Folder Structure

```
phase_09_iterators_generators/
├── 01_iterator_protocol/
│   └── 01_iterator_protocol_complete.py
├── 02_yield_keyword/
│   └── 02_yield_keyword_complete.py
├── 03_generator_expressions/
│   └── 03_generator_expressions_complete.py
├── 04_lazy_evaluation/
│   └── 04_lazy_evaluation_complete.py
├── 05_iterators_generators_real_world_problems/
│   └── 05_iterators_generators_real_world_problems_complete.py
├── README.md
├── notes.md
├── practice.md
└── interview_qanda.md
```

## What Is In Each File

| File | Examples |
|---|---|
| 01 Iterator protocol | iterable vs iterator, `iter()`, `next()`, `Count` custom iterator, manual iteration, `StopIteration`, `EmployeeIterator` |
| 02 `yield` keyword | `simple_generator`, `yield` vs `return`, multiple `yield`, generator state with `send()`, `infinite_counter`, `even_numbers`, `read_large_file` |
| 03 Generator expressions | basic syntax, list vs generator, `next()`, conditions, multiple conditions, memory efficiency, `calculate_prices`, large transactions |
| 04 Lazy evaluation | eager vs lazy, `lazy_numbers`, pipeline (`read_numbers` → `filter_even` → `square_numbers`), infinite numbers, `fetch_pages`, `document_chunk_generator` |
| 05 Real-world problems | `EmployeeIterator`, `log_reader`, `even_number_generator`, high-value transactions, `dataset_generator`, `api_page_generator`, RAG chunking, `batch_generator`, `sensor_data_stream`, `ai_dataset_loader` |

## Key Ideas

```
iterable  --iter()-->  iterator  --next()-->  value ... StopIteration
function with yield  -->  generator  (runs only when you ask for the next value)
[x for x in data]    -->  list       (all values now)
(x for x in data)    -->  generator  (one value at a time)
```

## How to Run

```
cd code/phase_09_iterators_generators/02_yield_keyword
python 02_yield_keyword_complete.py
```

Each file prints sections with a title for every example, so you can read the output top to bottom.

## Things to Know About These Files

- `Count` and `EmployeeIterator` return `self` from `__iter__`, so they are **single-pass**. A second loop over the same object gives nothing. Create a new object, or make `__iter__` return a fresh iterator, to loop again.
- `read_large_file()` yields from a hardcoded list so the output is predictable. A real large file is read with `with open(path) as file:` and `for line in file:` inside the generator.
- `batch_generator(data, batch_size)` uses `len(data)` and slicing, so it works on lists but raises `TypeError` for a generator. A version that uses `itertools.islice` works on any iterable.
- `memory_efficiency_example` explains the memory difference with text. You can measure it with `sys.getsizeof` or `tracemalloc`.
- `iter_function_example` calls `next()` five times on `"Python"`, so it prints `P y t h o`. A sixth call would give `n` and a seventh would raise `StopIteration`.
- `api_page_generator` and `fetch_pages` print inside the generator to show when each page is fetched, which proves that nothing runs until the value is requested.
- `calculate_prices` uses floats (`price * 1.18`). For real money use `Decimal` or whole units.
- The address in `<generator object ... at 0x...>` is different on every run.

## Skills After This Phase

- Explain what a `for` loop does internally
- Write iterators, generators and generator expressions
- Build lazy pipelines for large or infinite data
- Choose between a list and a generator
- Process files, API pages and documents without loading everything in memory