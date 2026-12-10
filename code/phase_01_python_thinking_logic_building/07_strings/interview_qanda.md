# Interview Questions & Answers - Strings

## Beginner

### 1. What is a string in Python?
An ordered, immutable sequence of characters, created with single, double or triple quotes.

### 2. What does immutable mean for strings?
A string cannot be changed after it is created. `text[0] = "J"` raises `TypeError`. Methods such as `upper()` or `replace()` return a new string.

### 3. How do you reverse a string?
`text[::-1]`. For `"Python"` the result is `"nohtyP"`.

### 4. What is the difference between indexing and slicing?
Indexing gets one character (`text[0]`). Slicing gets a part (`text[0:6]`). The start is included and the stop is not.

### 5. What is the difference between `find()` and `index()`?
Both return the position of the first match. If the text is missing, `find` returns `-1` and `index` raises `ValueError`.

### 6. What does `split()` do and what is `join()`?
`split()` breaks a string into a list. `", ".join(items)` joins a list of strings into one string, using the separator.

### 7. What is an f-string?
A string with `f` in front that can contain expressions in braces: `f"My name is {name} and I am {age}"`.

## Intermediate

### 8. What do these give: `text[7:18]` and `text[7:100]` for a string of 18 characters?
Both give the same result. A slice with a stop beyond the end does not fail. `text[100]` (an index) would raise `IndexError`.

### 9. What is the difference between `strip()`, `lstrip()` and `rstrip()`?
`strip()` removes whitespace at both ends, `lstrip()` only at the start, `rstrip()` only at the end. They do not touch the middle.

### 10. What is the difference between `title()` and `capitalize()`?
`title()` capitalizes every word (`"Python Programming"`). `capitalize()` only the first letter of the string and lowercases the rest (`"Python programming"`).

### 11. How do you check whether a string contains only digits?
`text.isdigit()`. It is `False` for `"-5"` and `"3.5"`, so use `try: int(text)` for general numbers.

### 12. How do you format a number with two decimals?
`f"{value:.2f}"`. Alignment: `{name:<15}` left, `{name:^15}` center, `{name:>15}` right.

### 13. Why does `"Age: " + 25` fail?
A string cannot be added to an int: `TypeError`. Use `"Age: " + str(25)` or an f-string.

### 14. How do you check whether a string is a palindrome?
Compare it with its reverse: `text == text[::-1]`. For real text, first lowercase it and remove spaces and punctuation.

### 15. How do you check whether two strings are anagrams?
Compare their sorted letters (`sorted(a.lower()) == sorted(b.lower())`) or compare character counts with `Counter`.

### 16. How do you reverse the words of a sentence?
`" ".join(sentence.split()[::-1])`. `"Python is easy to learn"` becomes `"learn to easy is Python"`.

## Advanced

### 17. Why is `"".join(parts)` better than `result += part` in a loop?
Each `+=` can create a new string and copy the old one, so the loop grows slow for large data. `join` builds the result once.

### 18. What is the time complexity of the character frequency script that uses `text.count(character)` for each distinct character?
O(n × k), because every `count` scans the whole text. `Counter(text)` does it in one pass, O(n).

### 19. Why is `"@" in email and "." in email` a weak email check?
It accepts invalid values such as `"@."` or `"a@b."`. Real validation uses a regular expression, a library, or sending a confirmation email.

### 20. Why does splitting CSV text with `split(",")` fail sometimes?
Fields can contain commas inside quotes, such as `"Smith, John"`. The `csv` module handles quoting correctly.

### 21. What are `\n`, `\t` and `\\`?
Escape characters: a new line, a tab, and one backslash. A raw string `r"C:\Users"` keeps backslashes without escaping.

### 22. How do you compare strings ignoring case?
`a.lower() == b.lower()`, or `a.casefold() == b.casefold()` for international text.

### 23. Why is the first line of a printed `"""` string blank?
If the text starts on the line after the opening quotes, the string begins with a newline. Start the text right after `"""` or use `.strip()`.

### 24. How would you implement string compression such as `aaabbc` → `a3b2c1`?
Loop through the characters, count repeated neighbours, and append the character and its count when it changes. Handle the last group, an empty string and a single character.

### 25. What does `"Programming".count("m")` return and why?
`2`, because `count` counts non-overlapping occurrences of the substring.

### 26. How do you count the words of a sentence correctly?
`len(sentence.split())`. `split()` without an argument splits on any whitespace, so extra spaces do not create empty words.

## Practical Tasks

1. Reverse a string and a sentence's words.
2. Check a palindrome ignoring case and spaces.
3. Count the characters of a text with `Counter`.
4. Validate a password with several rules.
5. Compress and decompress a string.
6. Clean user input with `strip()` and `lower()` before comparing it.
7. Format a table with aligned columns.