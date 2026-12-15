def first_unique(ch):
        seen = {}
        for s in ch:
                seen[s] = seen.get(s, 0) + 1
        for i, st in enumerate(ch):
                if seen[st] == 1:
                        return i
        return -1

str1 = "loveleetcode"
str2 = "leetcode"
str3 = "aabb"

print(first_unique(str1))
print(first_unique(str2))
print(first_unique(str3))