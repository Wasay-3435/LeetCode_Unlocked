
# 3. Longest Substring Without Repeating Characters

**Difficulty:** Medium

**Topics:** String, Hash Set, Sliding Window

## Problem Description

Given a string `s`, find the length of the longest substring without repeating characters.

A substring is a contiguous sequence of characters within a string.

### Example 1

**Input:**
```python
s = "abcabcbb"
```

**Output:**
```python
3
```

**Explanation:**

The longest substrings without repeating characters include `"abc"`, `"bca"`, and `"cab"`. Their length is 3.

### Example 2

**Input:**
```python
s = "bbbbb"
```

**Output:**
```python
1
```

### Example 3

**Input:**
```python
s = "pwwkew"
```

**Output:**
```python
3
```

**Explanation:**

The longest valid substrings include `"wke"` and `"kew"`.

---

## Approach 1: Brute Force

### Intuition

Generate substrings starting from every index and check whether they contain duplicate characters.

Use a set to track the characters in the current substring.

Stop extending a substring as soon as a duplicate character is encountered.

### Algorithm

1. Initialize `max_length = 0`.
2. Use an outer loop to select the starting index.
3. Create an empty set for each starting position.
4. Use an inner loop to extend the substring.
5. If the current character already exists in the set, stop extending.
6. Otherwise, add the character to the set.
7. Update the maximum substring length.
8. Return the maximum length.

### Code

```python
def length_of_longest_substring_brute_force(s: str) -> int:
    max_length = 0

    for i in range(len(s)):
        seen = set()

        for j in range(i, len(s)):
            if s[j] in seen:
                break

            seen.add(s[j])
            max_length = max(max_length, j - i + 1)

    return max_length
```

### Complexity Analysis

- **Time Complexity:** O(n²) — the nested loops may examine O(n²) substrings.
- **Auxiliary Space Complexity:** O(min(n, |Σ|)) — the set stores unique characters.

---

## Approach 2: Sliding Window (Optimized)

### Intuition

Instead of generating every substring from scratch, maintain a window using two pointers.

- `left`: Beginning of the current window.
- `right`: End of the current window.
- `seen`: Set containing characters currently inside the window.
- `max_length`: Longest valid window found so far.

Expand the window by moving `right`.

When a duplicate character appears, shrink the window from the left until the duplicate disappears.

Then add the new character and update the maximum length.

### Algorithm

1. Initialize an empty set, `left = 0`, and `max_length = 0`.
2. Iterate through the string using `right`.
3. Check whether the current character already exists in `seen`.
4. While a duplicate exists:
   - Remove `s[left]` from the set.
   - Increment `left`.
5. Add the current character to the set.
6. Calculate the current window length using `right - left + 1`.
7. Update `max_length`.
8. Return the maximum length.

### Code

```python
def length_of_longest_substring(s: str) -> int:
    seen = set()
    left = 0
    max_length = 0

    for right in range(len(s)):
        while s[right] in seen:
            seen.remove(s[left])
            left += 1

        seen.add(s[right])

        max_length = max(max_length, right - left + 1)

    return max_length
```

### Dry Run

**Input:**

```python
s = "abcabcbb"
```

Initial state:

```python
seen = set()
left = 0
max_length = 0
```

| right | Character | Action | Current Window | left | max_length |
|---:|---|---|---|---:|---:|
| 0 | a | Add a | a | 0 | 1 |
| 1 | b | Add b | ab | 0 | 2 |
| 2 | c | Add c | abc | 0 | 3 |
| 3 | a | Remove old a, add new a | bca | 1 | 3 |
| 4 | b | Remove old b, add new b | cab | 2 | 3 |
| 5 | c | Remove old c, add new c | abc | 3 | 3 |
| 6 | b | Remove a and b, add b | cb | 5 | 3 |
| 7 | b | Remove c and b, add b | b | 7 | 3 |

**Output:**

```python
3
```

### Complexity Analysis

- **Time Complexity:** O(n) average — both pointers move only forward. Each character is added to and removed from the set at most once.
- **Auxiliary Space Complexity:** O(min(n, |Σ|)) — the set stores unique characters in the current window.

---

## Complexity Comparison

| Metric | Brute Force | Sliding Window |
|---|---|---|
| Time | O(n²) | O(n) |
| Auxiliary Space | O(min(n, \|Σ\|)) | O(min(n, \|Σ\|)) |
| Technique | Nested Loops | Two Pointers |
| Data Structure | Hash Set | Hash Set |

## Key Takeaways

- A substring must contain consecutive characters.
- A Hash Set provides efficient duplicate detection.
- Sliding Window avoids repeatedly generating substrings.
- The `left` pointer moves forward when duplicates are found.
- The `right` pointer expands the window.
- The `while` loop is necessary because multiple characters may need to be removed.
- Window length is calculated using `right - left + 1`.
- Sliding Window improves the time complexity from O(n²) to O(n).

**Interview Pattern:** Variable-size Sliding Window + Hash Set.
