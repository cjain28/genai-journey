def contains_duplicate(nums):
        seen = set()
        for n in nums:
                if n in seen:
                        return True
                else:
                        seen.add(n)
        return False

n1 = [1,2,3,1]
n2 = [1,2,3,4]

print(contains_duplicate(n1))
print(contains_duplicate(n2))