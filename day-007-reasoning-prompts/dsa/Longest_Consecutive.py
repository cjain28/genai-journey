def longest_consecutive(nums):
        seen = set(nums)
        best = 0
        for n in seen:
                if n-1 not in seen:
                        length = 1
                        while n+length in seen:  #2,3,4
                                length += 1  #2,3,4
                        best = max(best, length)
        return best

nums1 = [100,4,200,1,3,2]
nums2 = [0,3,7,2,5,8,4,6,0,1]
print(longest_consecutive(nums1))
print(longest_consecutive(nums2))