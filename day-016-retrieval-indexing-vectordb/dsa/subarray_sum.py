def subarray(nums, k):
        count, total = 0, 0
        for i in range(len(nums)):
                total = 0
                for j in range(i, len(nums)):
                        total += nums[j]
                        if total == k:
                                count += 1
        return count


nums1 = [1, 1, 1]
k1 = 2
nums2 = [1, 2, 3]
k2 = 3

print(subarray(nums1, k1))
print(subarray(nums2, k2))