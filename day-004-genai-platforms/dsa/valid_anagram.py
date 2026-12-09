def valid_anagram(s, t):
        return sorted(s) == sorted(t)

def count_valid(s, t):
        if len(s) != len(t):
                return False
        count = {}
        for c in s:
                count[c] = count.get(c, 0) + 1
        for c in t:
                count[c] = count.get(c, 0) - 1
                if count[c] < 0:
                        return False
        return True

s1 = "anagram"
t1 = "nagaram"

s2 = "rat"
t2 = "cat"

print(valid_anagram(s1, t1))
print(valid_anagram(s2, t2))

print(count_valid(s1, t1))
print(count_valid(s2, t2))