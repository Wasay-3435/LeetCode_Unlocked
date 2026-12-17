
# Approach 1: Brute Force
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


# Approach 2: Hash Map (Optimized)
def group_anagrams(strs: list[str]) -> list[list[str]]:
    groups = {}

    for word in strs:
        key = "".join(sorted(word))

        if key not in groups:
            groups[key] = []

        groups[key].append(word)

    return list(groups.values())
