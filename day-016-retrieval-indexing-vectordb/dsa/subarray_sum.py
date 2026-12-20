def subarray(nums, k):
        count, total = 0, 0
        for i in range(len(nums)):
                total = 0
                for j in range(i, len(nums)):
                        total += nums[j]
                        if total == k:
                                count += 1
        return count

def subarray_fast(nums, k):
        running, result = 0, 0
        counts = {0: 1}
        for n in nums:
                running += n
                if running - k in counts:
                        result += counts[running - k]
                counts[running] = counts.get(running, 0) + 1
        return result

nums1 = [1, 1, 1]
k1 = 2
nums2 = [1, 2, 3]
k2 = 3

print(subarray(nums1, k1))
print(subarray(nums2, k2))
print(subarray_fast(nums1, k1))
print(subarray_fast(nums2, k2))        # expect 2
print(subarray_fast([1, -1, 0], 0))    # expect 3