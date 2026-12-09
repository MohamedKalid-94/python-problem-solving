# Practice - Strings

Run each script first. Then solve these.

## Basics

1. Create strings with single, double and triple quotes.
2. Print `He said, "Python is awesome!"` and `It's a beautiful day.` with and without escape characters.
3. Print a Windows path `C:\Users\Kalid` correctly. Then use a raw string.
4. Print a table row with a tab between "Name" and "Age".
5. What is the length of `"Hello, Python!"`?

## Indexing

6. Print the first, middle and last character of any word.
7. Print the second last character with a negative index.
8. What happens with `text[100]`? Write the error.
9. Try `text[0] = "J"`. Write the error and fix it with slicing.

## Slicing

10. Get the first 5 characters and the last 5 characters of a sentence.
11. Print every second character, starting from index 1.
12. Reverse a string.
13. Slice `"Artificial Intelligence"` into the two words without typing the numbers (use `find`).
14. What does `text[3:100]` return?
15. Print a word without its first and last character.

## Iteration

16. Print each character on a new line with `for`, `while` and `enumerate`.
17. Count the uppercase letters of a string.
18. Print the characters at even indexes only.
19. Build a new string with every character doubled.

## Searching and Replacing

20. Find the position of a word. What do `find` and `index` do when it is missing?
21. Count how many times a letter appears.
22. Replace every space with an underscore.
23. Replace only the first occurrence (`replace(old, new, 1)`).
24. Check whether a string starts and ends with given text (`startswith`, `endswith`).

## Formatting

25. Print your name and age with an f-string.
26. Print a price with exactly 2 decimals and with thousands separators.
27. Print the same sentence with `.format()` and `%`.
28. Print a table with left, center and right aligned columns.
29. Format a number as a percentage (`f"{0.256:.1%}"`).

## Splitting and Joining

30. Split a sentence into words and count them.
31. Join a list of words with ` - `.
32. Split text into lines with `splitlines()`.
33. Split `"Apple,Banana,Orange"` and print each item.
34. Why does `"a,b,\"c,d\"".split(",")` give the wrong result for real CSV? What would you use instead?
35. Join a list of numbers into one string (convert them first).

## Methods

36. Convert `"python programming"` to upper, lower, title and capitalized form.
37. Check whether strings are alphabetic, numeric or alphanumeric.
38. Remove spaces from both ends, the left only and the right only.
39. Does `text.strip()` change `text`? Prove it.
40. Check why `"-5".isdigit()` is `False` and convert such input safely.
41. Clean `"  PyThOn  "` into `"python"` in one line.

## Algorithms

42. Check a palindrome ignoring case and spaces (`"A man a plan a canal Panama"`).
43. Check whether two words are anagrams.
44. Count the frequency of each character with `Counter`.
45. Reverse the words of a sentence. Then reverse each word but keep the order.
46. Find the first non-repeating character.
47. Check whether two strings are rotations of each other.

## Patterns and Validators

48. Count vowels and consonants.
49. Count the words of a sentence that has extra spaces.
50. Write a password check: at least 8 characters, a digit, an uppercase and a lowercase letter.
51. Write an email check with `re`. Which inputs does the simple `"@" in email and "." in email` accept wrongly?
52. Compress `"aaabbbcc"` to `"a3b3c2"`. Test with `""` and `"a"`.
53. Decompress `"a3b3c2"` back.

## Challenge

54. Write a program that reads a sentence and prints the longest word.
55. Write a Caesar cipher that shifts letters by 3.
56. Count how many times each word appears in a paragraph, ignoring case and punctuation.
57. Explain in a comment why `"".join(parts)` is better than `+=` in a loop.