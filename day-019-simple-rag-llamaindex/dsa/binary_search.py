def binary_search(nums, target):
        # i = 0
        # while (i < len(nums)):
        #         if nums[i] == target:
        #                 return i
        #         i += 1
        # return -1
        i, j = 0, len(nums) - 1
        while (i <= j):
                mid = (i + j) // 2
                if nums[mid] == target:
                        return mid
                elif nums[mid] < target:
                        i = mid + 1
                elif nums[mid] > target:
                        j = mid - 1
                        
        return -1

nums1 = [-1, 0, 3, 5, 9, 12]
target1 = 9 # output 4.

nums2 = [-1, 0, 3, 5, 9, 12]
target2 = 2 # output -1.

print(binary_search(nums1, target1))
print(binary_search(nums2, target2))