def Anagram(words):
    groups = {}
    for word in words:
        key = str(sorted(word))
        if key not in groups:
            groups[key] = []
        groups[key].append(word)
    return list(groups.values())
words = ["eat", "tea", "tan", "ate", "nat", "bat"]
result = Anagram(words)
print(result)
