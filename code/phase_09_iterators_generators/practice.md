# Practice - Iterators and Generators

Run each file first and read the output. Then solve these. For every problem write the **function** (return or yield the result) and check it with `assert` lines, including an empty input.

## 01 Iterator Protocol

1. Create an iterator from a list with `iter()` and read three items with `next()`.
2. Call `next()` one more time than there are items. What error do you get?
3. Use `next(iterator, "done")` to avoid the error.
4. Call `next()` six times on `iter("Python")` and then once more.
5. Write a `for` loop by hand using `iter()`, `next()` and `StopIteration` (like `manual_iterator_example`).
6. Write `Count(maximum)` yourself. Loop over it twice. What do you notice?
7. Change `Count` so you can loop over it any number of times.
8. Write `Countdown(start)` that counts from `start` to 1.
9. Write `EvenNumbers(limit)` as a custom iterator.
10. Write `Reversed(sequence)` as a custom iterator that walks a list backwards.
11. Write `EmployeeIterator` so that it also skips empty names.
12. Is a list an iterable or an iterator? Is a file? Is a generator? Prove each with `hasattr(obj, "__next__")`.

## 02 yield Keyword

13. Write `simple_generator` and print the generator object. What does it show?
14. Compare `return_example()` and `yield_example()`: what does each give back?
15. Write `multiple_yield_generator` with print statements. In which order are the messages and values printed?
16. Write `state_generator` and use `send()`. What happens if you call `send("x")` before the first `next()`?
17. Write `running_total()` with `send()`: every value you send is added to a total.
18. Write `infinite_counter()` and take the first 10 values with `itertools.islice`.
19. Write `even_numbers(numbers)` and test it with `range(1, 11)`.
20. Write `fibonacci()` as an infinite generator.
21. Write `countdown(n)` that yields `n` down to 1.
22. Write `read_lines(path)` that reads a real text file with `with open(...)` and yields one stripped line at a time.
23. Show that a generator can be used only once.
24. Use `yield from` to join two lists and to flatten a nested list.

## 03 Generator Expressions

25. Write `(number for number in range(1, 6))`. What does `print()` show?
26. Write the same data as a list comprehension and a generator expression and compare the output.
27. Use `next()` on `(n * n for n in range(1, 6))` three times.
28. Write a generator expression that keeps even numbers from 1 to 10.
29. Write one that keeps numbers divisible by 2 **and** 3 from 1 to 19. What do you get?
30. Use a generator expression inside `sum`, `max`, `any` and `all`.
31. Compare `sys.getsizeof` of a list and a generator of 100,000 numbers.
32. Write `calculate_prices(prices)` that adds 18% tax. Round the results to 2 decimals.
33. Write a generator expression that keeps transactions with `amount > 1000`.
34. Why does a generator expression give nothing the second time you loop over it?

## 04 Lazy Evaluation

35. Write `lazy_numbers()` that prints `Generating: n` before each value. Call `next()` twice and read the order of the output.
36. Compare eager (`[n * 2 for n in range(5)]`) and lazy output for the same data.
37. Write the pipeline `read_numbers → filter_even → square_numbers`. What values do you get?
38. Add a print to each pipeline stage and watch how the values flow through all stages one by one.
39. Write `infinite_numbers()` and stop it with `itertools.takewhile`.
40. Write `fetch_pages(total_pages)` with a print. Call `next()` twice. Which pages were fetched?
41. Write `document_chunk_generator(documents)` with chunk size 3. Test it on two short sentences.
42. Create `(n for n in range(1000000))` and read 2 values. Why is it instant?

## 05 Real-World Problems

43. Write `log_reader(logs)` and then a second generator that keeps only the `ERROR` lines.
44. Write `dataset_generator(size)` and read the first three values of a size of 1,000,000.
45. Write `api_page_generator(total_pages)` that yields dictionaries. Stop after page 2 and show that page 3 was never created.
46. Write `batch_generator(data, batch_size)`. Test it with a list of 10 and size 3.
47. Try `batch_generator` with a generator as input. What error do you get? Rewrite it with `itertools.islice` so it works.
48. Write `sensor_data_stream()` and read the first 5 values.
49. Write `ai_dataset_loader(dataset)` that yields `{"input": item, "processed": item.upper()}`.
50. Write `document_chunk_generator(documents, chunk_size)` with a chunk size of your choice.
51. Write `EmployeeIterator` and loop over it twice. Fix it so the second loop works.

## Challenge Problems

52. Build a pipeline that reads a text file line by line, strips lines, drops empty lines, splits into words and counts the words.
53. Write a CSV reader generator that yields one dictionary per row.
54. Write `first_match(iterable, predicate, default=None)` using `next()` and a generator expression.
55. Measure the memory of a list and a generator of 1,000,000 numbers with `tracemalloc`.
56. Write a moving average generator with `collections.deque(maxlen=window)`.
57. Write a paginated API simulator that stops when a page is empty.
58. Explain in your own words (in a comment) why an iterator is "used up" and what you would change to make a collection loopable many times.