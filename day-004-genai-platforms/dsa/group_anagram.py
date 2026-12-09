def group_anagram(str):
        seen = {}
        for s in str:
                key = "".join(sorted(s))
                if key in seen:
                        seen[key].append(s)
                else:
                        seen[key] = [s]
        return list(seen.values())
s = ["eat","tea","tan","ate","nat","bat"]
print(group_anagram(s))