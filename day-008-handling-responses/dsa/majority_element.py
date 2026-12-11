def majority_element(nums):
        count = {}
        for n in nums:
                count[n] = count.get(n, 0) + 1
        return max(count, key=count.get)

nums1 = [3,2,3]
nums2 = [2,2,1,1,1,2,2]
nums3 = [1,1,2]
print(majority_element(nums1))
print(majority_element(nums2))
print(majority_element(nums3))