
# Approach 1: Brute Force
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


# Approach 2: Sliding Window (Optimized)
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
