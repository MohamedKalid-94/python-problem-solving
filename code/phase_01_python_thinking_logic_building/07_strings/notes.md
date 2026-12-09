# Notes - Strings

## 1. Creating Strings

```python
message = "Hello, Python!"
name = 'Kalid'
text = """Line 1
Line 2"""                      # multiline
```

- Single and double quotes are the same. Use the other kind inside: `"It's"` or `'He said "hi"'`.
- Triple quotes keep line breaks. The text starts right after the quotes, so a newline right after `"""` gives a blank first line.
- Strings are **immutable** (they cannot be changed in place).

### Escape characters

| Escape | Meaning |
|---|---|
| `\n` | new line |
| `\t` | tab |
| `\"` / `\'` | a quote |
| `\\` | one backslash (`"C:\\Users\\Kalid"`) |

- Raw string `r"C:\Users"` keeps backslashes as they are.

## 2. Indexing

```
 P  y  t  h  o  n
 0  1  2  3  4  5
-6 -5 -4 -3 -2 -1
```

- `text[0]` is `P`, `text[-1]` is `n`, `len(text) - 1` is the last positive index.
- An index outside the string raises `IndexError`.
- `text[0] = "J"` raises `TypeError` (immutable).

## 3. Slicing

`text[start:stop:step]`: `start` is included, `stop` is **not**.

| Slice | Result for `"Python Programming"` |
|---|---|
| `text[0:6]` | `Python` |
| `text[7:18]` | `Programming` |
| `text[:6]` | `Python` (from the start) |
| `text[7:]` | `Programming` (to the end) |
| `text[::2]` | every second character |
| `text[::-1]` | reversed |

- `"PythonProgramming"[::2]` is `PtoPormig` and `[1::2]` is `yhnrgamn`.
- Slicing with out-of-range numbers does not fail: `text[5:100]` gives the rest.
- Last N characters: `text[-12:]`. Reverse: `text[::-1]` (`nohtyP`).

## 4. Looping

```python
for character in text:                  # characters
    print(character)

for index, character in enumerate(text):   # index and character
    print(index, character)

index = 0
while index < len(text):                # while with an index
    print(text[index])
    index += 1
```

## 5. Searching and Replacing

| Method | Does | If missing |
|---|---|---|
| `find(sub)` | first position | `-1` |
| `index(sub)` | first position | `ValueError` |
| `count(sub)` | how many times | `0` |
| `replace(old, new)` | new string with all replaced | unchanged copy |

```python
"Python Programming".find("Program")      # 7
"Programming".count("m")                  # 2
"I like Java".replace("Java", "Python")   # "I like Python"
```

- `"y" in text` is the simple yes / no check.
- `replace` is case-sensitive and replaces every occurrence.

## 6. Formatting

```python
f"My name is {name} and I am {age} years old."     # f-string (preferred)
"My name is {} from {}.".format(name, city)         # .format()
"Name: %s, Age: %d" % (name, age)                   # old % style
```

| Alignment | Meaning | Example |
|---|---|---|
| `{name:<15}` | left, width 15 | `\|Python         \|` |
| `{name:^15}` | centered | `\|    Python     \|` |
| `{name:>15}` | right | `\|         Python\|` |

- Numbers: `f"{price:.2f}"` for two decimals, `f"{n:,}"` for thousands separators.

## 7. Splitting and Joining

```python
"Python is easy".split()          # ['Python', 'is', 'easy']  (any whitespace)
"Apple,Banana".split(",")         # ['Apple', 'Banana']
"Python\nJava".splitlines()       # ['Python', 'Java']
", ".join(["Python", "Java"])     # "Python, Java"
```

- `join` is called on the **separator** and needs a list of strings.
- `", ".join(...)` is much faster than `+=` in a loop.
- `split(",")` does not handle quoted commas. Use the `csv` module for real CSV data.

## 8. Methods

| Group | Methods |
|---|---|
| case | `upper()`, `lower()`, `title()`, `capitalize()`, `swapcase()` |
| checks | `isalpha()`, `isdigit()`, `isalnum()`, `islower()`, `isupper()` |
| cleaning | `strip()`, `lstrip()`, `rstrip()` |

```python
"python Programming".title()      # "Python Programming"
"python Programming".capitalize() # "Python programming"
"   Python   ".strip()            # "Python"
"Python123".isalnum()             # True
```

- Every method returns a **new** string. `text.strip()` does not change `text`.
- `strip()` removes spaces at both ends, not in the middle.
- `isdigit()` is `False` for `"-5"` or `"3.5"`.

## 9. String Algorithms

```python
text == text[::-1]                             # palindrome
sorted(word1.lower()) == sorted(word2.lower()) # anagram
for ch in sorted(set(text)): print(ch, text.count(ch))   # character frequency
" ".join(sentence.split()[::-1])               # reverse the words
```

- A palindrome check should ignore case, spaces and punctuation: clean the text first.
- Anagram: same letters, same counts.
- `"Python is easy to learn"` reversed by words gives `learn to easy is Python`.

## 10. Patterns and Validators

| Pattern | Rule used | Limit |
|---|---|---|
| vowel counter | `character in "aeiou"` after `lower()` | English vowels only |
| word counter | `len(sentence.split())` | punctuation stays attached |
| password | `len(password) >= 8` | length only |
| email | `"@" in email and "." in email` | accepts `@.` |
| compression | group repeated characters: `aaabb` → `a3b2` | test empty and one-character input |

For real validation use a regular expression (`re` module) or a library.

## Common Mistakes

| Mistake | Result |
|---|---|
| `text.upper()` without saving | the original stays unchanged |
| `text[len(text)]` | `IndexError` |
| `"Age: " + 25` | `TypeError` (convert with `str()` or use an f-string) |
| `index("x")` when missing | `ValueError` (use `find`) |
| comparing "Python" and "python" | `False` (case-sensitive) |
| `"".join([1, 2])` | `TypeError` (needs strings) |
| building a long string with `+=` in a loop | slow, use `join` |

## Quick Revision

- Strings are immutable. Methods return new strings.
- Index from 0 (or -1 from the end). Slices exclude the stop.
- `[::-1]` reverses. `split()` and `join()` are opposites.
- `find` returns `-1`, `index` raises an error.
- Prefer f-strings.
- Clean (`strip`, `lower`) before you compare or validate.