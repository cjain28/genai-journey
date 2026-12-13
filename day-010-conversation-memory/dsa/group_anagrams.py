def ga(str):
        seen = {}
        for s in str:
                key = "".join(sorted(s))
                if key in seen:
                        seen[key].append(s)
                else:
                        seen[key] = [s]
        return list(seen.values())


str1 = ["eat","tea","tan","ate","nat","bat"]
str2 = [""]
str3 = ["a"]

print(ga(str1))
print(ga(str2))
print(ga(str3))