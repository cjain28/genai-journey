def group_anagram(s):
        seen = {}
        for str in s:
                key = "".join(sorted(str))
                if key in seen:
                      seen[key].append(str)
                else:
                       seen[key] = [str]
        return list(seen.values())

s1 = ["eat","tea","tan","ate","nat","bat"]
s2 = [""]
s3 = ["a"]

print(group_anagram(s1))
print(group_anagram(s2))
print(group_anagram(s3))