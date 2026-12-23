def two_sum(nums, target):
        i, j = 0, len(nums) - 1
        while(i < j):
                total = nums[i] + nums[j]
                if total == target:
                        return [i, j]
                elif total > target:
                        j -= 1
                elif total < target:
                        i += 1

nums1 = [2, 7, 11, 15]
target1 = 9 ## output [0, 1].
nums2 = [1, 3, 4, 6, 8]
target2 = 10 ## output [2, 3].
print(two_sum(nums1, target1))
print(two_sum(nums2, target2))