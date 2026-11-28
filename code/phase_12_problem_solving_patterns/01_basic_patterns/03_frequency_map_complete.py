"""
Frequency Map Pattern: key = item, value = how many times it appears.
Two things are "the same" if their frequency maps are equal.
Time O(n), space O(k).
"""


def build_frequency(items):
    frequency = {}
    for item in items:
        frequency[item] = frequency.get(item, 0) + 1
    return frequency


def is_anagram(word1, word2):
    return build_frequency(word1) == build_frequency(word2)


def first_unique_char(text):
    frequency = build_frequency(text)
    for char in text:                # second pass keeps the original order
        if frequency[char] == 1:
            return char
    return None


def same_frequency(list1, list2):
    return build_frequency(list1) == build_frequency(list2)


def word_frequency(sentence):
    return build_frequency(sentence.lower().split())


if __name__ == "__main__":
    assert build_frequency([10, 20, 10]) == {10: 2, 20: 1}
    assert is_anagram("listen", "silent") is True
    assert is_anagram("aab", "ab") is False
    assert first_unique_char("aabbcddee") == "c"
    assert first_unique_char("aabb") is None
    assert same_frequency([1, 2, 2, 3], [1, 2, 3, 2]) is True
    assert same_frequency([1, 2], [1, 1]) is False
    assert word_frequency("AI uses Python python") == {"ai": 1, "uses": 1, "python": 2}
    print("Frequency map: all checks passed")