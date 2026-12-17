
# 49. Group Anagrams

**Difficulty:** Medium

**Topics:** Array, String, Hash Map, Sorting

## Problem Description

Given an array of strings, group the anagrams together. You can return the answer in any order.

Two strings are anagrams if they contain exactly the same characters with the same frequencies, but potentially in a different order.

### Example 1

**Input:**
```python
strs = ["eat", "tea", "tan", "ate", "nat", "bat"]
```

**Output:**
```python
[
    ["eat", "tea", "ate"],
    ["tan", "nat"],
    ["bat"]
]
```

### Example 2

**Input:**
```python
strs = [""]
```

**Output:**
```python
[[""]]
```

### Example 3

**Input:**
```python
strs = ["a"]
```

**Output:**
```python
[["a"]]
```

---

## Approach 1: Brute Force

### Intuition

For each word, sort its characters and compare the sorted representation with the first word of every existing group.

If a matching group is found, append the word to it. Otherwise, create a new group.

### Algorithm

1. Initialize an empty list called `groups`.
2. Iterate through each word.
3. Sort the current word to generate its anagram key.
4. Compare the key with the sorted first word of each existing group.
5. If a matching group exists, append the word and stop searching.
6. If no matching group exists, create a new group.
7. Return all groups.

### Code

```python
def group_anagrams_brute_force(strs: list[str]) -> list[list[str]]:
    groups = []

    for word in strs:
        sorted_word = "".join(sorted(word))
        found = False

        for group in groups:
            if "".join(sorted(group[0])) == sorted_word:
                group.append(word)
                found = True
                break

        if not found:
            groups.append([word])

    return groups
```

### Complexity Analysis

Let:
- n = number of words.
- k = maximum length of a word.

- **Time Complexity:** O(n² × k log k) — each word may be compared against O(n) existing groups, and sorting costs O(k log k).
- **Auxiliary Space Complexity:** O(nk) — storage for the groups and sorted representations.

---

## Approach 2: Hash Map (Optimized)

### Intuition

Anagrams produce the same sorted representation.

For example:

```text
eat → aet
tea → aet
ate → aet

tan → ant
nat → ant

bat → abt
```

We use a dictionary where:
- The key is the sorted representation of a word.
- The value is a list containing all words with that key.

This allows us to group anagrams without searching through existing groups.

### Algorithm

1. Initialize an empty dictionary called `groups`.
2. Iterate through every word.
3. Sort the characters of the word and join them to create a key.
4. If the key does not exist, initialize an empty list for it.
5. Append the original word to the corresponding list.
6. Return the dictionary values as a list.

### Code

```python
def group_anagrams(strs: list[str]) -> list[list[str]]:
    groups = {}

    for word in strs:
        key = "".join(sorted(word))

        if key not in groups:
            groups[key] = []

        groups[key].append(word)

    return list(groups.values())
```

### Dry Run

**Input:**

```python
strs = ["eat", "tea", "tan", "ate", "nat", "bat"]
```

Initial dictionary:

```python
groups = {}
```

| Word | Sorted Key | Dictionary Action |
|---|---|---|
| eat | aet | Create `aet`, add eat |
| tea | aet | Add tea to `aet` |
| tan | ant | Create `ant`, add tan |
| ate | aet | Add ate to `aet` |
| nat | ant | Add nat to `ant` |
| bat | abt | Create `abt`, add bat |

Final dictionary:

```python
{
    "aet": ["eat", "tea", "ate"],
    "ant": ["tan", "nat"],
    "abt": ["bat"]
}
```

Return:

```python
list(groups.values())
```

**Output:**

```python
[
    ["eat", "tea", "ate"],
    ["tan", "nat"],
    ["bat"]
]
```

### Complexity Analysis

Let:
- n = number of words.
- k = maximum length of a word.

- **Time Complexity:** O(n × k log k) — sorting each word takes O(k log k), and dictionary operations take O(1) average time.
- **Auxiliary Space Complexity:** O(nk) — the dictionary stores the grouped words and their keys.

---

## Complexity Comparison

| Metric | Brute Force | Hash Map |
|---|---|---|
| Time | O(n² × k log k) | O(n × k log k) |
| Auxiliary Space | O(nk) | O(nk) |
| Technique | Group Comparison | Hashing |
| Sorting | Yes | Yes |

## Key Takeaways

- Anagrams contain the same characters with identical frequencies.
- Sorting characters creates a common representation for anagrams.
- A dictionary groups words using that representation as a key.
- Dictionary lookup and insertion take O(1) average time.
- Hash maps eliminate repeated searches through existing groups.
- The optimized approach has O(n × k log k) time complexity.

**Interview Pattern:** Hash Map + Sorting + String Processing.

**Further optimization:** For lowercase English letters, character-frequency tuples can replace sorting and achieve O(nk) time.
