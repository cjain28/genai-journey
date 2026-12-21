def is_anagram(s, t):
        return  sorted(s)==sorted(t)

def count_is_anagram(s, t):
        if len(s) != len(t):
                return False
        count = {}
        for str1 in s:
                count[str1] = count.get(str1, 0) + 1
        for tt in t:
                count[tt] = count.get(tt, 0) - 1
        return all(v == 0 for v in count.values())
s1 = "listen"
t1= "silent"
s2 = "rat"
t2 = "car"

print(is_anagram(s1, t1))
print(is_anagram(s2, t2))
print(count_is_anagram(s1, t1))
print(count_is_anagram(s2, t2))