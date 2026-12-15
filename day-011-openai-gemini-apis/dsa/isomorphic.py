def isomorphic(s, t):
        s_to_t = {}
        t_to_s = {}
        for a, b in zip(s, t):
                if a in s_to_t and s_to_t[a] != b:
                        return False
                if b in t_to_s and t_to_s[b] != a:
                        return False
                s_to_t[a] = b
                t_to_s[b] = a
        return True

s1 = "egg"
t1 = "add"

s2 = "foo"
t2 = "bar"

s3 = "badc"
t3 = "baba"
print(isomorphic(s1, t1))
print(isomorphic(s2, t2))
print(isomorphic(s3, t3))