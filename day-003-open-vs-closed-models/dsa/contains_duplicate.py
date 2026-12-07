def dup(nums):
        seen = set()
        for n in nums:
                if n in seen:
                        return True
                seen.add(n)
        return False


def duplicate(nums):
        return len(set(nums)) != len(nums)

nums1 = [1, 2, 3, 1]
nums2 = [1, 2, 3, 4]
print(duplicate(nums1))
print(duplicate(nums2))
print(dup(nums1))
print(dup(nums2))