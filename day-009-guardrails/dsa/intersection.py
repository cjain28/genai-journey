def inter(a, b):
        seen =  set()
        sb = set(b)
        for n in a:
                if n in sb:
                        seen.add(n)
        return list(seen)

a1 = [1,2,2,1]
b1 = [2,2]
a2 = [4,9,5]
b2 = [9,4,9,8,4]
a3 = [1,2,3]
b3 = [4,5]

print(inter(a1, b1))
print(inter(a2, b2))
print(inter(a3, b3))